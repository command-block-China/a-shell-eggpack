#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""wisdom —— 终端贤者随机语录

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/wisdom.py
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

QUOTES = [
    "你无法两次踏进同一条终端，因为 a-shell 会重置窗口。",
    "rm -rf 是唯一一个「越确认越后悔」的命令。",
    "There is no place like ~/",
    "The best way to predict the future is to git commit it.",
    "如果你迷路了，输入 pwd，然后接受现实。",
    "A shell is just a window with commitment issues.",
    "不要害怕 404，它只是宇宙在说「这里什么都没有，包括答案」。",
    "编译失败是编译器在保护你，免受自己代码的伤害。",
    "所谓「生产环境」，就是一台没有人敢碰的机器。",
    "今天也是适合备份的一天。",
    "写代码五分钟，改错号两小时——这说明写的时候很快乐。",
    "没有 bug，只有尚未被文档承认的特性。",
]

# ========================================
def egg_wisdom():
    w("\n" + CYAN + "「" + random.choice(QUOTES) + "」" + RESET + "\n")
    w(DIM + "—— 终端贤者" + RESET + "\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_wisdom()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
