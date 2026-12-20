#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""progress —— 假安装进度条

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/progress.py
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
def egg_progress():
    stages = ["解压宇宙基础包", "编译量子内核", "下载更多内存", "重写物理定律", "校准你的耐心"]
    n = len(stages)
    w("\n")
    for s, name in enumerate(stages, 1):
        w("  [%d/%d] %s\n  " % (s, n, name))
        for p in range(21):
            w("\r  " + "".join("#" if i < p else "." for i in range(20)) + " %3d%%" % (p * 5))
            flush()
            ms(8 + random.randrange(60))
        w("\n")
    w("\n" + GREEN + "安装完成。" + RESET + "\n")
    w(DIM + "（实际上什么也没安装，磁盘占用 0 字节。）" + RESET + "\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_progress()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
