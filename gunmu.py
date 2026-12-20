#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""滚木 —— 整屏白

把光标一藏，整块屏幕涂成白色，按回车（或任意键 + 回车）恢复。
尺寸走总控 cbterm，所以白屏正好铺满你这一块屏幕，不会留一条黑边。

用法：
    滚木           白屏，等回车
    滚木 5         白屏 5 秒后自己恢复
    滚木 --back    反过来，纯黑（想切回暗色用）
"""

import shutil
import sys
import time

try:
    from cbterm import W, H
except Exception:
    try:
        _s = shutil.get_terminal_size((80, 24))
        W, H = max(30, _s.columns), max(10, _s.lines)
    except Exception:
        W, H = 80, 24

WHITE = "\033[107m\033[97m"     # 亮白背景 + 白字
BLACK = "\033[40m\033[30m"      # 黑底黑字
RESET = "\033[0m"
HOME = "\033[H"
CLEAR = "\033[2J"


def paint(bg, rows, cols):
    """铺一块纯色，最后一行不加换行，免得顶出滚动"""
    row = " " * cols
    sys.stdout.write(CLEAR + HOME + "\033[?25l" + bg)
    sys.stdout.write("\n".join([row] * max(1, rows - 1)))
    sys.stdout.flush()


def restore():
    try:
        sys.stdout.write(RESET + CLEAR + HOME + "\033[?25h")
        sys.stdout.flush()
    except Exception:
        pass


def main(argv):
    args = argv[1:]
    bg = WHITE
    wait = None

    if "-h" in args or "--help" in args:
        sys.stdout.write(__doc__)
        return 0
    if "--back" in args or "-b" in args:
        bg = BLACK

    for a in args:
        if a.isdigit():
            wait = int(a)
            break

    try:
        paint(bg, H, W)
        if wait is not None:
            time.sleep(wait)
        elif sys.stdin.isatty():
            try:
                sys.stdin.readline()      # 回车
            except Exception:
                pass
        else:
            time.sleep(1.0)
    finally:
        restore()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except BaseException:
        restore()
        sys.exit(0)
