#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""train —— 一列火车横穿终端

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/train.py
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
def egg_train():
    art = [
        "      __________      ",
        "  ___|  ________|___  ",
        " |___|_|        |___| ",
        "  (o)            (o)  ",
    ]
    ln = len(art[0])
    w(E + "[2J" + E + "[H")
    x = max(0, min(W - 1, 107) - ln)     # 车头先贴着右边停一下
    while x > -ln:
        w(E + "[H")
        for row in art:
            pad = x if x > 0 else 0
            body = row[-x:] if x < 0 else row
            w(" " * pad + body + E + "[K\n")
        flush()
        ms(35)
        x -= 2
    w(E + "[H" + E + "[J")
    w(DIM + "（致敬 sl。这列火车不载人，也不耽误你上班。）" + RESET + "\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_train()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
