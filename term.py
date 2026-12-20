#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""term —— 终端尺寸总控

所有彩蛋命令都从这里取尺寸，改一次，全部跟着变。

用法：
    term            看看现在是多少、动画会用多大
    term 100 30     强制按 100 列 × 30 行排版
    term auto       删掉强制值，恢复自动检测
    term test       画一个刚好填满屏幕的边框，看真实可用区
"""

import os
import sys
import time

import cbterm

E = "\033"
RESET = E + "[0m"
DIM = E + "[2m"
BOLD = E + "[1m"
CYAN = E + "[36m"
GREEN = E + "[32m"
YELLOW = E + "[33m"


def w(s):
    sys.stdout.write(s)


def flush():
    sys.stdout.flush()


def draw_box():
    """画一个刚好 W×H 的框（少画一行，免得顶出滚动）"""
    cols, rows = cbterm.size()
    top = "┌" + "─" * max(0, cols - 2) + "┐"
    mid = "│" + " " * max(0, cols - 2) + "│"
    bot = "└" + "─" * max(0, cols - 2) + "┘"
    body = [top] + [mid] * max(0, rows - 3) + [bot]
    w(E + "[2J" + E + "[H")
    w("\n".join(body))
    w(E + "[2;3H" + DIM + "这个框应该刚好贴住屏幕，四条边都在才对" + RESET)
    flush()
    time.sleep(2.5)
    w(E + "[2J" + E + "[H")


def report():
    cols, rows = cbterm.size()
    aw, ah = cbterm.anim_size()
    src = {"env": "环境变量 CB_W / CB_H", "conf": "~/.cbterm.conf 里的固定值",
           "auto": "自动检测"}.get(cbterm.source(), cbterm.source())

    w("\n" + BOLD + "终端尺寸总控" + RESET + "\n\n")
    w("  列 = " + BOLD + str(cols) + RESET + "    行 = " + BOLD + str(rows) + RESET +
      "    来源：" + DIM + src + RESET + "\n")
    w("  一行最多放 " + str(cols) + " 个英文字符，中文大约 " + str(cols // 2) + " 个\n")
    w("  动画类命令（matrix / crt / train / yay / ba）会用 " +
      CYAN + "%d × %d" % (aw, ah) + RESET + "\n")

    term = os.environ.get("TERM", "?")
    color = os.environ.get("COLORTERM", "")
    w("  TERM = " + term + ("   COLORTERM = " + color if color else "") + "\n")

    conf = cbterm._read_conf()
    if conf:
        w("  当前固定值：" + GREEN + "%d %d" % conf + RESET + "（" + cbterm.CONF + "）\n")
    else:
        w("  没有固定值，全部走" + DIM + "自动检测" + RESET + "\n")

    w("\n  改尺寸：\n")
    w("    term 100 30     " + DIM + "强制 100 列 30 行（数字随便改）" + RESET + "\n")
    w("    term auto       " + DIM + "删掉固定值，恢复自动" + RESET + "\n")
    w("    term test       " + DIM + "画个边框，看真实可用区" + RESET + "\n")
    w("\n  " + YELLOW + "觉得显示折行、动画被切掉，就先跑 term test 看一眼。" + RESET + "\n\n")


def main(argv):
    args = argv[1:]
    if not args:
        report()
        return 0

    a = args[0].lower()
    if a in ("test", "-t"):
        draw_box()
        report()
        return 0

    if a in ("auto", "reset", "-r"):
        cbterm.write_conf(None, None)
        w(GREEN + "[ok]" + RESET + " 已删除 " + cbterm.CONF + "，恢复自动检测\n")
        report()
        return 0

    if a in ("-h", "--help", "help"):
        w("\n用法：term [列 行 | auto | test]\n\n")
        w("  term            看当前尺寸\n")
        w("  term 100 30     强制 100×30\n")
        w("  term auto       恢复自动\n")
        w("  term test       画边框测试\n\n")
        return 0

    if len(args) >= 2 and args[0].isdigit() and args[1].isdigit():
        c, l = int(args[0]), int(args[1])
        if c < cbterm.MIN_W or l < cbterm.MIN_H:
            w(YELLOW + "[!]" + RESET + " 太小了，最小 %d×%d\n" % (cbterm.MIN_W, cbterm.MIN_H))
            return 1
        cbterm.write_conf(c, l)
        w(GREEN + "[ok]" + RESET + " 已固定为 %d×%d，所有命令下次运行生效\n" % (c, l))
        return 0

    w(YELLOW + "[!]" + RESET + " 看不懂这个参数：%s\n" % " ".join(args))
    w("试试 " + BOLD + "term" + RESET + " 看用法\n")
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except (KeyboardInterrupt, BrokenPipeError):
        sys.exit(0)
