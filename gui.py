#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gui —— 彩蛋包的字符图形界面（TUI）

a-Shell 里没有窗口系统、没有图形库，画不了像素，也收不到点击。
能做的"图形界面"是这种：整屏彩色面板 + 边框 + 状态栏，用编号选，回车执行。

用法：
    gui            画出面板
    gui 3          直接跑第 3 个
    gui --live     面板常驻，每秒刷时钟（Ctrl-C 退出）
    gui -h         帮助
"""

import os
import shutil
import subprocess
import sys
import time
import unicodedata

try:
    from cbterm import W, H
except Exception:
    try:
        _s = shutil.get_terminal_size((80, 24))
        W, H = max(40, _s.columns), max(14, _s.lines)
    except Exception:
        W, H = 80, 24

R = "\033[0m"
B = "\033[1m"
DIM = "\033[2m"
CY = "\033[36m"
YE = "\033[33m"
WH = "\033[97m"
BGC = "\033[48;5;236m"
SEL = "\033[7m"
CLR = "\033[2J\033[H"

# (命令, 一句话, 图标色)
ITEMS = [
    ("matrix",  "数字雨",           36),
    ("ba",      "动画",             97),
    ("train",   "火车",             33),
    ("maze",    "迷宫",             32),
    ("crt",     "老电视",           37),
    ("yay",     "撒花",             35),
    ("ghost",   "幽灵",             37),
    ("crash",   "蓝屏",             34),
    ("hack",    "入侵",             32),
    ("weather", "假天气",           36),
    ("potato",  "土豆",             33),
    ("wisdom",  "毒鸡汤",           35),
    ("secret",  "秘密",             36),
    ("roulette","轮盘",             31),
    ("coffee",  "咖啡",             33),
    ("coin",    "抛硬币",           33),
    ("dice",    "骰子",             37),
    ("progress","进度条",           32),
    ("luck",    "运势",             35),
    ("滚木",    "整屏白",           97),
    ("term",    "屏幕尺寸",         36),
]


def dw(s):
    """显示宽度：中文/全角算 2"""
    n = 0
    for c in s:
        n += 2 if unicodedata.east_asian_width(c) in "WF" else 1
    return n


def pad(s, n):
    s = str(s)
    d = dw(s)
    if d > n:
        out, w = "", 0
        for c in s:
            cw = 2 if unicodedata.east_asian_width(c) in "WF" else 1
            if w + cw > n:
                break
            out += c + ""
            w += cw
        return out
    return s + " " * (n - d)


def frame(w, h, sel=None, note=""):
    """拼一屏幕，返回字符串"""
    inner = w - 2
    out = []
    # 标题栏
    t = " 彩蛋包 "
    tm = " " + time.strftime("%H:%M:%S") + " "
    fill = inner - dw(t) - dw(tm) - 2
    if fill < 2:
        out.append("┌" + "─" * inner + "┐")
    else:
        out.append("┌─" + B + CY + t + R + "─" * fill + DIM + tm + R + "─┐")
    out.append("│" + pad("", inner) + "│")

    # 算格子：列数随宽度变
    cols = 3 if w >= 76 else (2 if w >= 52 else 1)
    cw = (inner - 1 - (cols - 1) * 2) // cols
    name_w = min(10, max(6, cw - 8))
    rows = (len(ITEMS) + cols - 1) // cols
    body = []
    for r in range(rows):
        line = "│ "
        for c in range(cols):
            i = r + c * rows
            if i >= len(ITEMS):
                line += " " * cw + "  "
                continue
            cmd, desc, col = ITEMS[i]
            cell = "\033[%dm◆\033[0m " % col + pad(cmd, name_w) + DIM + pad(desc, min(12, max(0, cw - name_w - 6))) + R
            if sel is not None and i == sel % len(ITEMS):
                cell = SEL + pad("%02d " % (i + 1) + cmd + "  " + desc, cw) + R
            else:
                cell = pad("%02d " % (i + 1), 3) + cell
            line += cell + "  "
        body.append(pad_ansi(line, inner) + " │")
    avail = h - 6
    if len(body) > avail:
        body = body[:avail]
    top = max(0, (avail - len(body)) // 2)
    for _ in range(top):
        out.append("│" + pad("", inner) + "│")
    out.extend(body)
    for _ in range(avail - len(body) - top):
        out.append("│" + pad("", inner) + "│")

    # 状态栏
    if note:
        bar = note
    elif inner >= 52:
        bar = " 输入编号 + 回车执行   ·   gui --live 常驻看时钟   ·   Ctrl-C 退出"
    elif inner >= 34:
        bar = " 输编号+回车   ·   Ctrl-C 退"
    else:
        bar = " 输编号+回车"
    out.append("│" + BGC + WH + pad(" " + bar, inner) + R + "│")
    out.append("└" + "─" * inner + "┘")
    return "\n".join(out)


def pad_ansi(s, n):
    """按可见宽度补齐到 n（粗略：去掉转义序列算）"""
    import re
    vis = re.sub(r"\033\[[0-9;]*m", "", s)
    d = dw(vis)
    return s + " " * max(0, n - d)


def main(argv):
    a = [x for x in argv[1:] if x not in ("-h", "--help")]
    if "-h" in argv or "--help" in argv:
        sys.stdout.write(__doc__)
        return 0
    if a and a[0].isdigit():
        i = int(a[0]) - 1
        if 0 <= i < len(ITEMS):
            sys.stdout.write(CLR)
            try:
                subprocess.call([ITEMS[i][0]])
            except FileNotFoundError:
                sys.stdout.write("没装 %s\n" % ITEMS[i][0])
            return 0
    if a and a[0] in ("--live", "-l"):
        try:
            while True:
                sys.stdout.write(CLR + frame(W, H, sel=int(time.time()) // 2) + "\n")
                sys.stdout.flush()
                time.sleep(1)
        except KeyboardInterrupt:
            sys.stdout.write(R + CLR)
            return 0
    sys.stdout.write(CLR + frame(W, H) + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except (KeyboardInterrupt, BrokenPipeError):
        sys.stdout.write(R + CLR)
        sys.exit(0)
