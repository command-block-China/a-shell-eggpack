#!/bin/sh
# install.sh —— a-shell 彩蛋包（每个彩蛋一个独立命令，没有 candybag 了）
#
# 用法：
#   curl -L https://raw.githubusercontent.com/command-block-China/a-shell-eggpack/main/install.sh | sh
#
# 装完的样子：
#   ~/Documents/eggs/ghost.py     ← 每个彩蛋一个独立 py 文件
#   ~/Documents/bin/ghost         ← 3 行的启动器，exec python3 上面那个文件
REPO="command-block-China/a-shell-eggpack"
BRANCH="${CB_REF:-main}"   # CB_REF=<commit> 可锁定某个提交，保证拿到的不是 CDN 旧缓存

# 顺序：GitHub 原始地址最新（但有几分钟缓存），jsDelivr 快但 @分支 会滞后 12 小时
case "$BRANCH" in
    [0-9a-f][0-9a-f][0-9a-f][0-9a-f]*) _gh="https://github.com/$REPO/raw/$BRANCH"; _raw="https://raw.githubusercontent.com/$REPO/$BRANCH" ;;
    *)                                   _gh="https://github.com/$REPO/raw/refs/heads/$BRANCH"; _raw="https://raw.githubusercontent.com/$REPO/$BRANCH" ;;
esac

MIRRORS="
$_gh
https://cdn.jsdelivr.net/gh/$REPO@$BRANCH
https://gh-proxy.com/https://raw.githubusercontent.com/$REPO/$BRANCH
https://gcore.jsdelivr.net/gh/$REPO@$BRANCH
$_raw
https://fastly.jsdelivr.net/gh/$REPO@$BRANCH
"

[ -n "$CB_MIRROR" ] && MIRRORS="$CB_MIRROR"   # 想指定镜像：CB_MIRROR=https://... sh install.sh

BIN="$HOME/Documents/bin"
DOC="$HOME/Documents"
EGGDIR="$DOC/eggs"

EGGS="ghost potato crash wisdom secret roulette matrix hack train coffee coin dice progress luck crt weather yay maze term gunmu gui"

say()  { printf '\033[36m==>\033[0m %s\n' "$1"; }
warn() { printf '\033[33m[!]\033[0m %s\n' "$1"; }
ok()   { printf '\033[32m[ok]\033[0m %s\n' "$1"; }

mkdir -p "$BIN" "$EGGDIR"

# ---------------------------------------------------------------
# fetch <仓库内路径> <本地目标>
fetch() {
    _name="$1"
    _dest="$2"
    _r=0
    while [ "$_r" -lt 2 ]; do            # 一轮不行整条再来一轮，CDN 偶尔抽风
        _r=$(( _r + 1 ))
        for _m in $MIRRORS; do
            rm -f "$_dest"
            curl -L --connect-timeout 5 --max-time 45 -o "$_dest" "$_m/$_name" 2>/dev/null
            # 镜像挂了会返回错误页，别把它当文件（.html 本身就是网页，只看状态码那种）
            case "$_name" in
                *.html) _bad='^ *(404:|429:|500:|503:|error|Couldn.t find|Failed to resolve|rate limit)' ;;
                *)      _bad='^ *(<!doctype|<html|404:|429:|500:|503:|error|Couldn.t find|Failed to resolve|Package size exceeded|rate limit)' ;;
            esac
            if [ -s "$_dest" ] && ! grep -qiE "$_bad" "$_dest"; then
                case "$_name" in
                    *.html) grep -q "<title>EGGPACK</title>" "$_dest" || continue ;;
                esac
                return 0
            fi
        done
        sleep 1
    done
    rm -f "$_dest"
    return 1
}

# mkc <命令名> <egg 名>   生成 3 行启动器
mkc() {
    printf '#!/bin/sh\nexec python3 "$HOME/Documents/eggs/%s.py" "$@"\n' "$2" > "$BIN/$1"
    chmod +x "$BIN/$1" 2>/dev/null
}

# ---------------------------------------------------------------
# 0. 清掉上一代 candybag 的残留（就是它把命令搞坏的）
say "清理旧版 candybag"
for _f in "$BIN/candybag" "$BIN/candybag.wasm" \
          "$DOC/candybag.py" "$DOC/candybag.c" "$DOC/candybag.wasm" \
          "$BIN/yay" "$DOC/yay.py" "$DOC/maze.py" "$BIN/maze"; do
    [ -e "$_f" ] && rm -f "$_f" && ok "删掉 $_f"
done

# 1. 依赖检查
if ! command -v python3 >/dev/null 2>&1; then
    warn "没有 python3，全部彩蛋都跑不了：pkg install python3"
fi

# 2. 下载每个彩蛋（一个彩蛋一个文件）
say "下载彩蛋（18 个单文件）"
FAILED=""
for _e in $EGGS; do
    if fetch "$_e.py" "$EGGDIR/$_e.py"; then
        mkc "$_e" "$_e"
        printf '    %-10s ok\n' "$_e"
    else
        printf '    %-10s 失败\n' "$_e"
        FAILED="$FAILED $_e"
    fi
done
mkc sl train          # 老规矩：sl 也是一列火车
mkc 滚木 gunmu         # 中文名：滚木 → 整屏白
mkc gunmu gunmu

# 总控模块：所有命令都从这里取屏幕尺寸（缺了也能跑，各自量）
say "下载尺寸总控 cbterm.py"
fetch cbterm.py "$EGGDIR/cbterm.py" || warn "cbterm.py 没下下来 —— 命令仍然能跑，只是 term 用不了"

# 3. 独立的几个命令
say "下载 menu / random / doctor / ba / badapple"
for _c in menu random doctor ba badapple app; do
    if fetch "$_c" "$BIN/$_c"; then
        chmod +x "$BIN/$_c"
        printf '    %-10s ok\n' "$_c"
    else
        printf '    %-10s 失败\n' "$_c"
        FAILED="$FAILED $_c"
    fi
done

# 4. Bad Apple 本体
say "下载 badapple.py"
fetch badapple.py "$DOC/badapple.py" || FAILED="$FAILED badapple.py"
say "下载图形界面 eggpack.html"
fetch eggpack.html "$DOC/eggpack.html" || FAILED="$FAILED eggpack.html"

if [ -f "$DOC/badapple.mp4" ]; then
    ok "badapple.mp4 已存在，跳过（13.8MB 不用重复下）"
else
    say "下载 badapple.mp4（13.8MB，慢就等一会儿）"
    fetch badapple.mp4 "$DOC/badapple.mp4" || warn "视频没下下来，稍后手动放到 ~/Documents/badapple.mp4"
fi

# 5. 收尾
echo
if [ -n "$FAILED" ]; then
    warn "这几个没下成功：$FAILED"
    warn "换个网络（4G/热点）再跑一次，或者用 install_local.sh 离线装（zip 里带着全部文件）"
else
    ok "全部装好"
fi

printf '\n试试这些（都是独立命令）：\n'
printf '    menu           看看有哪些\n'
printf '    random         随机来一个\n'
printf '    ghost          幽灵终端\n'
printf '    train  /  sl   火车过站\n'
printf '    yay            撒彩带\n'
printf '    maze           迷宫小游戏\n'
printf '    term           看屏幕多少列多少行（所有命令按它适配）\n'
printf '    滚木           整屏白（回车恢复，或滚木 3 白 3 秒）\n'
printf '    ba             Bad Apple 字符动画（首次转换要等 1-2 分钟）\n\n'

case ":$PATH:" in
    *":$BIN:"*) ;;
    *) warn "PATH 里没有 $BIN，先敲：export PATH=\"\$HOME/Documents/bin:\$PATH\"，或者在 ~/.profile 里加一行" ;;
esac
