#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""luck —— 今日运势（按日期固定）

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/luck.py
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

MOOD = ["大吉", "中吉", "小吉", "平", "末吉", "凶（但没人在意）"]

ADVICE = [
    "今天写下的代码，明天会成为别人的谜题。",
    "适合备份，不适合 rm -rf。",
    "有人会在你身后看你屏幕，请把窗口调小。",
    "今日宜早睡，忌硬撑。",
    "会有一个 bug 自己消失，别问为什么。",
    "你的终端今天心情不错，可以多敲两条命令。",
    "别在深夜重构，你会恨早上的自己。",
    "今天适合把「以后再说」的事做掉一件。",
]

# ========================================
def egg_luck():
    seed = int(time.time()) // 86400
    r = random.Random(seed)          # 同一天结果固定
    w("\n  " + BOLD + "今日运势：" + r.choice(MOOD) + RESET + "\n\n")
    w("  " + r.choice(ADVICE) + "\n\n")
    w(DIM + "  （种子来自今天的日期，明天会自动换一份。）" + RESET + "\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_luck()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
