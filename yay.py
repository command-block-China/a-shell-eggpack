#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""yay —— 撒彩带（耶！按屏幕大小）

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/yay.py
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
def egg_yay():
    COLS = max(24, min(W - 1, 100))
    ROWS = max(8, min(H - 6, 18))
    N = max(20, COLS * ROWS // 14)
    glyph = "*+oxv."
    col = [RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN]

    fx = [1.0 + random.random() * (COLS - 4) for _ in range(N)]
    fy = [-random.random() * 18 for _ in range(N)]
    vy = [0.18 + random.randrange(45) / 200.0 for _ in range(N)]
    ci = [random.randrange(6) for _ in range(N)]

    w(E + "[2J" + E + "[H" + E + "[?25l")
    w(BOLD + YELLOW + "   \\o/    \\o/    \\o/     耶！！！" + RESET + "\n")
    w(DIM + "   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~" + RESET + "\n")

    try:
        for f in range(52):
            grid = [[" "] * COLS for _ in range(ROWS)]
            cidx = [[0] * COLS for _ in range(ROWS)]
            for i in range(N):
                fy[i] += vy[i]
                fx[i] += (random.randrange(5) - 2) * 0.12
                fx[i] = min(max(fx[i], 0.0), COLS - 1.0)
                fy[i] = min(max(fy[i], 0.0), ROWS - 1.0)
                r, c = int(fy[i]), int(fx[i])
                if 0 <= r < ROWS and 0 <= c < COLS:
                    grid[r][c] = glyph[ci[i] % 6]
                    cidx[r][c] = ci[i] + 1
            if f:
                w(E + "[%dA" % ROWS)
            buf = []
            for r in range(ROWS):
                last = 0
                for c in range(COLS):
                    cc = cidx[r][c]
                    if cc != last:
                        buf.append(RESET if cc == 0 else col[cc - 1])
                        last = cc
                    buf.append(grid[r][c])
                if last:
                    buf.append(RESET)
                buf.append("\n")
            w("".join(buf))
            flush()
            ms(105)
    finally:
        w(E + "[?25h")
    w("\n" + BOLD + MAGENTA + "  耶！彩带飘完了，地上有点乱。" + RESET + "\n")
    w(DIM + "  （虚拟彩带，不用扫。）" + RESET + "\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_yay()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
