#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""coin —— 抛硬币

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/coin.py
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
def egg_coin():
    frames = ["( - )", "( | )", "( O )", "( | )"]
    w("\n  ")
    for i in range(14):
        w("\r  " + BOLD + YELLOW + frames[i % 4] + RESET)
        flush()
        ms(60 + i * 12)
    head = random.randrange(2) == 0
    w("\r  " + BOLD + ("正面 —— 今天适合先做最难的那件事。" if head
                        else "反面 —— 今天适合先把桌面收拾了。") + RESET + "\n\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_coin()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
