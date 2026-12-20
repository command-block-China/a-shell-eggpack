#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hack —— 假入侵滚屏（最后会坦白）

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/hack.py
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
def egg_hack():
    w(E + "[2J" + E + "[H")
    w(GREEN + "root@a-shell" + RESET + ":" + BLUE + "~" + RESET + "# ./hack --target=phone\n\n")
    for _ in range(16):
        k = random.randrange(10)
        if k == 0:
            w(GREEN + "[*] 扫描目标 192.168.%d.%d ..." % (random.randrange(255), random.randrange(255)) + RESET + "\n")
        elif k == 1:
            w(GREEN + "[+] 22/tcp 开放 (ssh)" + RESET + "\n")
        elif k == 2:
            w(GREEN + "[+] 443/tcp 开放 (https)" + RESET + "\n")
        elif k == 3:
            w(YELLOW + "[!] 防火墙规则有点随缘，绕一下" + RESET + "\n")
        elif k == 4:
            w(GRAY + "[*] 抓包中，已捕获 %d 个包" % (1000 + random.randrange(9000)) + RESET + "\n")
        elif k == 5:
            w(GREEN + "[+] 哈希 0x%04x%04x 命中字典：hunter2" % (random.randrange(65536), random.randrange(65536)) + RESET + "\n")
        elif k == 6:
            w(GREEN + "[*] 提权中 ..." + RESET + "\n")
        elif k == 7:
            w(GREEN + "[+] 已获得 root（并不是）" + RESET + "\n")
        elif k == 8:
            w(GREEN + "[*] 正在把你的壁纸换成猫 ..." + RESET + "\n")
        else:
            w(YELLOW + "[!] 检测到良心，进程已终止" + RESET + "\n")
        flush()
        ms(120 + random.randrange(180))
    w("\n" + E + "[41m" + E + "[97m" + BOLD + "  ACCESS  GRANTED  " + RESET + "\n")
    ms(700)
    w(DIM + "\n……开玩笑的。你的手机好好的，壁纸也还在。" + RESET + "\n")
    line()


if __name__ == "__main__":
    random.seed()
    try:
        egg_hack()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
