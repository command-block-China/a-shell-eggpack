#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""potato —— 把系统变成一颗土豆

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/potato.py
"""

import random
import shutil
import sys
import time

# ---- 终端尺寸总控：有 cbterm 就用它，没有就自己量一遍 ----
try:
    from cbterm import W, H
except Exception:
    try:
        _s = shutil.get_terminal_size((80, 24))
        W, H = max(30, _s.columns), max(10, _s.lines)
    except Exception:
        W, H = 80, 24

E = "\033"
RESET = E + "[0m"
DIM = E + "[2m"
BOLD = E + "[1m"
RED = E + "[31m"
GREEN = E + "[32m"
YELLOW = E + "[33m"
BLUE = E + "[34m"
MAGENTA = E + "[35m"
CYAN = E + "[36m"
GRAY = E + "[90m"


def w(s):
    sys.stdout.write(s)


def flush():
    sys.stdout.flush()


def ms(v):
    time.sleep(v / 1000.0)


def line():
    w(DIM + "\u2500" * max(12, min(W - 1, 40)) + RESET + "\n")

# ========================================
def egg_potato():
    w("\n" + YELLOW + BOLD + "[ POTATO.EXE ]" + RESET + "\n")
    w("正在将系统转化为碳水化合物...\n  ")
    for _ in range(20):
        w("█")
        flush()
        ms(40)
    w(" 100%\n\n")
    w("  CPU:  马铃薯淀粉核心 × 4\n")
    w("  内存: 约 2 颗土豆（其中 1 颗已发芽）\n")
    w("  存储: 薯条卷，可用空间取决于切法\n")
    w("  网络: 土豆电池供电，延迟 = 挖一颗土豆的时间\n")
    w("  内核: Potato Kernel 3.14\n\n")
    w(YELLOW + "系统已成功土豆化。" + RESET + "\n")
    w(DIM + "（没有任何文件受伤害，除了你的期待。）" + RESET + "\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_potato()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
