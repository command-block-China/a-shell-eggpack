#!/bin/sh
# install_local.sh —— 离线安装（文件和本脚本放在同一个文件夹里）
#
# 用法：
#   cd 到解压出来的文件夹
#   sh install_local.sh
#
# 不需要联网，不需要编译，不需要 GitHub 登录。
SRC=$(cd "$(dirname "$0")" 2>/dev/null && pwd) || SRC="$PWD"
[ -n "$SRC" ] || SRC="$PWD"

BIN="$HOME/Documents/bin"
DOC="$HOME/Documents"
EGGDIR="$DOC/eggs"
EGGS="ghost potato crash wisdom secret roulette matrix hack train coffee coin dice progress luck crt weather yay maze term gunmu gui"

say()  { printf '\033[36m==>\033[0m %s\n' "$1"; }
warn() { printf '\033[33m[!]\033[0m %s\n' "$1"; }
ok()   { printf '\033[32m[ok]\033[0m %s\n' "$1"; }

[ -d "$SRC/eggs" ] || { warn "这个目录里没有 eggs/ —— 先把压缩包解开，再在这个文件夹里跑"; exit 1; }

mkdir -p "$BIN" "$EGGDIR"

say "清理旧版 candybag"
for _f in "$BIN/candybag" "$BIN/candybag.wasm" "$DOC/candybag.py" "$DOC/candybag.c" \
          "$BIN/yay" "$DOC/yay.py" "$DOC/maze.py" "$BIN/maze"; do
    [ -e "$_f" ] && rm -f "$_f" && ok "删掉 $_f"
done

mkc() {
    printf '#!/bin/sh\nexec python3 "$HOME/Documents/eggs/%s.py" "$@"\n' "$2" > "$BIN/$1"
    chmod +x "$BIN/$1" 2>/dev/null
}

say "装彩蛋（每个一个文件）"
_n=0
for _e in $EGGS; do
    if [ -f "$SRC/eggs/$_e.py" ]; then
        cp "$SRC/eggs/$_e.py" "$EGGDIR/$_e.py" && mkc "$_e" "$_e" && _n=$((_n + 1))
    else
        warn "缺 eggs/$_e.py"
    fi
done
mkc sl train
mkc 滚木 gunmu
mkc gunmu gunmu
[ -f "$SRC/eggs/cbterm.py" ] && cp "$SRC/eggs/cbterm.py" "$EGGDIR/cbterm.py"
ok "$_n 个彩蛋装好了（含尺寸总控 term）"
[ -f "$SRC/eggpack.html" ] && cp "$SRC/eggpack.html" "$DOC/eggpack.html"

say "装 menu / random / doctor / ba / badapple"
for _c in menu random doctor ba badapple app; do
    if [ -f "$SRC/$_c" ]; then
        cp "$SRC/$_c" "$BIN/$_c" && chmod +x "$BIN/$_c"
    else
        warn "缺 $_c"
    fi
done

[ -f "$SRC/badapple.py" ] && cp "$SRC/badapple.py" "$DOC/badapple.py"

if [ -f "$DOC/badapple.mp4" ]; then
    ok "badapple.mp4 已在，跳过"
elif [ -f "$SRC/badapple.mp4" ]; then
    say "复制 badapple.mp4（13.8MB，几秒钟）"
    cp "$SRC/badapple.mp4" "$DOC/badapple.mp4"
fi

command -v python3 >/dev/null 2>&1 || warn "没有 python3：pkg install python3"
command -v ffmpeg  >/dev/null 2>&1 || warn "没有 ffmpeg：pkg install ffmpeg（只有 ba 需要）"

echo
ok "装完了"
printf '    menu    看看有哪些命令\n'
printf '    ghost   随便挑一个试试\n'
printf '    ba      Bad Apple\n\n'

case ":$PATH:" in
    *":$BIN:"*) ;;
    *) warn "PATH 里没有 $BIN：export PATH=\"\$HOME/Documents/bin:\$PATH\"" ;;
esac
