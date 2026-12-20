#!/bin/sh
# app —— 在 Safari 里打开彩蛋包网页版（真图形界面）
#
#   app          复制链接 + 尝试唤出浏览器
#   app url      只打印链接
#   app local    起本地服务器（离线用，窗口别关）
#
# 说明：a-Shell 的 open 对 .html 文件只能把文件丢给系统分享面板
# （Quick Look 渲染不了网页），所以这里改走 GitHub Pages 的 http 链接。
# jsDelivr 会把 .html 当 text/plain 发，Safari 只显示源码，用不了。

# 主用：豆包 CDN（国内直连快，content-type 是 text/html，Safari 能正常渲染）
URL="https://aka.doubaocdn.com/s/oqfU8hLDmp"
# 备用：GitHub Pages（同样 text/html，国内时快时慢）
URL2="https://command-block-china.github.io/a-shell-eggpack/eggpack.html"
LOCAL="$HOME/Documents/eggpack.html"

case "$1" in
    -h|--help)
        sed -n '2,10p' "$0" | sed 's/^# \{0,1\}//'
        exit 0
        ;;
    url)
        echo "$URL"
        echo "$URL2"
        exit 0
        ;;
    local|serve)
        if [ ! -f "$LOCAL" ]; then
            echo "本地没有 eggpack.html，先重装一次" >&2
            exit 1
        fi
        cd "$HOME/Documents" || exit 1
        echo "本地服务：http://127.0.0.1:8765/eggpack.html"
        echo "Safari 地址栏输这个；这个窗口别关（iPad 分屏最稳）。Ctrl-C 结束。"
        exec python3 -m http.server 8765 --bind 127.0.0.1
        ;;
esac

# ① 链接进剪贴板 —— 切到 Safari 粘一下就成，最稳
copied=""
if command -v pbcopy >/dev/null 2>&1; then
    if printf '%s' "$URL" | pbcopy 2>/dev/null; then
        copied=1
        echo "① 链接已复制到剪贴板，切到 Safari 粘贴即可"
    fi
fi

# ② 试着直接唤起浏览器（能通最好，通不了就走 ①）
opened=""
if command -v open >/dev/null 2>&1; then
    open "$URL" >/dev/null 2>&1 && opened=1
    if [ -z "$opened" ]; then
        open -a Safari "$URL" >/dev/null 2>&1 && opened=1
    fi
fi

if [ -n "$opened" ]; then
    echo "② 已请求用浏览器打开"
elif [ -n "$copied" ]; then
    echo "② 唤不起浏览器，用 ① 的剪贴板"
else
    echo "② 这个环境没有 pbcopy/open，手动把下面的链接敲进 Safari"
fi

cat <<EOF

   弹的是分享面板、不是浏览器？
     → 面板里选「Safari」，或者直接切到 Safari 地址栏粘贴（已复制）。

   没网 / CDN 打不开？
     → app local   起本地服务，Safari 访问 127.0.0.1:8765

   链接：$URL
   备用：$URL2
EOF
