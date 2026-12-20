#!/bin/sh
# app —— 用系统浏览器打开 eggpack.html（真图形界面）
P="$HOME/Documents/eggpack.html"

if [ ! -f "$P" ]; then
    printf '没找到 %s\n' "$P" >&2
    printf '重装一次（安装脚本会带上网页版）：\n' >&2
    printf '  curl -L https://cdn.jsdelivr.net/gh/command-block-China/a-shell-eggpack@main/install.sh | sh\n' >&2
    exit 1
fi

if command -v open >/dev/null 2>&1; then
    open "$P" && exit 0
fi
if command -v xdg-open >/dev/null 2>&1; then
    xdg-open "$P" && exit 0
fi

cat <<EOF
这个环境没有 open 命令，手动打开吧：

  1. 打开「文件」App
  2. 进 「我的 iPhone / 在 a-Shell 上 / Documents」
  3. 点 eggpack.html —— 会问用哪个 App，选 Safari

路径：$P
EOF
