#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ghost —— 幽灵终端：假装有人路过

a-shell 彩蛋包里的一个独立命令（单文件，不依赖别的脚本）。
直接跑：python3 ~/Documents/eggs/ghost.py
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

def prompt(who):
    w(GRAY + who + "@a-shell" + RESET + " " + BLUE + "~" + RESET + " % ")

# ========================================
def egg_ghost():
    w(E + "[2J" + E + "[H")
    w(GRAY + "[system] session restored from a forgotten window..." + RESET + "\n\n")
    ms(400)
    w(YELLOW + "Last login: Thu Jan  1 03:14:15 1970" + (" on ttys000" if W >= 48 else "") + RESET + "\n")
    prompt("ghost")
    w("rm -rf / --no-preserve-root\n")
    ms(500)
    w(RED + "rm: it is not wise to delete the ground you stand on." + RESET + "\n")
    ms(400)
    prompt("ghost")
    w("sudo make me a sandwich\n")
    ms(300)
    w(GREEN + "[sudo] password for ghost: ********" + RESET + "\n")
    ms(400)
    w(YELLOW + "What? Make it yourself." + RESET + "\n")
    ms(300)
    prompt("ghost")
    w("exit\n\n")
    ms(300)
    w(GRAY + "[system] the ghost has left the terminal." + RESET + "\n")
    line()
    w("彩蛋 " + BOLD + "ghost" + RESET + " —— 它只是路过，什么也没删。\n")


if __name__ == "__main__":
    random.seed()
    try:
        egg_ghost()
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    finally:
        try:
            w(E + "[?25h" + RESET)
            flush()
        except Exception:
            pass
