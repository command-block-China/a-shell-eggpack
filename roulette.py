#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""roulette —— 彩蛋轮盘

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/roulette.py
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

OUTCOMES = [
    GREEN + "恭喜！你获得了一次免费的重启机会（但没人会去用）。" + RESET,
    RED + "不幸：你的文件正在生闷气，原因是文件名里有个空格。" + RESET,
    YELLOW + "命运：面包将在 3 秒后变凉，这与代码无关。" + RESET,
    CYAN + "启示：鱼不会说话，但它会记仇。" + RESET,
    MAGENTA + "魔术：你的帽子消失了。它一直都在，只是你换了视角。" + RESET,
    BLUE + "预言：月亮今天不上班，请自行发光。" + RESET,
    DIM + "[空]" + RESET + " 轮盘转到了空白——这就是生活。",
]

# ========================================
def egg_roulette():
    print()
    w(DIM + "彩蛋轮盘转动中" + RESET)
    flush()
    for i in range(12):
        w(".")
        flush()
        ms(70 + (i * 13) % 90)
    w("\n\n  " + random.choice(OUTCOMES) + "\n\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_roulette()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
