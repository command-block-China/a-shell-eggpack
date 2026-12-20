#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""crt —— 关机特效（按屏幕大小）

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/crt.py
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
def egg_crt():
    w(E + "[2J" + E + "[H")
    cols = max(20, min(W - 1, 110))
    rows = max(4, min(H - 4, 12))
    while rows > 0:
        w(E + "[H")
        for _ in range(rows):
            w((GRAY + "▒" + RESET) * cols + "\n")
        flush()
        ms(180)
        rows //= 2
    w(E + "[H" + E + "[2J")
    w(DIM + "  ▪\n" + RESET)
    ms(400)
    w(E + "[2J" + E + "[H")
    w(GRAY + "  signal lost." + RESET + "\n\n")
    w("  别担心，屏幕没坏，你的手机也没关机。\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_crt()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
