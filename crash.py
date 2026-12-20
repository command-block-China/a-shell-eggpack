#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""crash —— 假内核崩溃（别担心）

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/crash.py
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
def egg_crash():
    w("\n" + E + "[41m" + E + "[97m" + BOLD + "  KERNEL  PANIC  " + RESET + "\n\n")
    w("  a-shell has encountered an unexpected amount of whimsy.\n" if W >= 58
      else "  a-shell met too much whimsy.\n")
    w("  Error code: 0xDEADBEEF (but not really)\n" if W >= 44 else "  Error code: 0xDEADBEEF\n")
    w("  Dumping fake memory... ")
    flush()
    n_hex = max(4, min(48, (W - 26) * 8 // 17))   # 按屏幕宽度决定伪造多少字节
    for i in range(n_hex):
        w("%02x" % ((i * 37 + 11) & 0xFF))
        if i % 8 == 7:
            w(" ")
        flush()
        ms(15)
    w("\n\n")
    ms(600)
    w(DIM + "  just kidding. nothing is broken." + RESET + "\n")
    w("  输入 " + BOLD + "menu" + RESET + " 看看其他彩蛋。\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_crash()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
