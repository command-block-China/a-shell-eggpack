#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dice —— 掷骰子

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/dice.py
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

FACES = [
    ["+-----+", "|     |", "|  o  |", "|     |", "+-----+"],
    ["+-----+", "| o   |", "|     |", "|   o |", "+-----+"],
    ["+-----+", "| o   |", "|  o  |", "|   o |", "+-----+"],
    ["+-----+", "| o o |", "|     |", "| o o |", "+-----+"],
    ["+-----+", "| o o |", "|  o  |", "| o o |", "+-----+"],
    ["+-----+", "| o o |", "| o o |", "| o o |", "+-----+"],
]

# ========================================
def egg_dice():
    w("\n")
    for f in range(8):
        v = random.randrange(6)
        if f:
            w(E + "[5A")
        for r in FACES[v]:
            w("   " + CYAN + r + RESET + "\n")
        flush()
        ms(70 + f * 25)
    v = random.randrange(6)
    w(E + "[5A")
    for r in FACES[v]:
        w("   " + BOLD + YELLOW + r + RESET + "\n")
    w("\n   掷出 " + BOLD + str(v + 1) + RESET + " 点。\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_dice()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
