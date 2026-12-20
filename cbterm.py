#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cbterm —— 终端尺寸总控（所有命令共用这一份判断）

优先级：
    环境变量 CB_W / CB_H   >   ~/.cbterm.conf   >   自动检测   >   80×24

什么时候需要手动设：手机横竖屏切换后检测不到、开了外接键盘、
字号调到特别大导致实际列数变少 —— 这时 `term 100 30` 强制一下就好。
"""

import os
import shutil

CONF = os.path.join(os.path.expanduser("~"), ".cbterm.conf")

MIN_W, MIN_H = 30, 10
SANITY_MAX = 400          # 防止某些环境报出天文数字

# 动画类命令最多用这么宽：再宽字符比例就不像 4:3 了（badapple 同样用 107）
ANIM_MAX_W = 107


def _read_conf():
    """读 ~/.cbterm.conf，格式就两个数字：列 行"""
    try:
        with open(CONF, "r") as f:
            parts = f.read().split()
        if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
            c, l = int(parts[0]), int(parts[1])
            if c > 0 and l > 0:
                return c, l
    except Exception:
        pass
    return None


def write_conf(cols=None, rows=None):
    """写死一个尺寸；传 None 表示删掉、恢复自动"""
    if cols is None or rows is None:
        try:
            os.remove(CONF)
        except OSError:
            pass
        return None
    with open(CONF, "w") as f:
        f.write("%d %d\n" % (cols, rows))
    return cols, rows


def _auto():
    """自动检测：先问系统，再看 COLUMNS/LINES，最后 80×24"""
    c = l = 0
    try:
        s = shutil.get_terminal_size()
        c, l = s.columns, s.lines
    except Exception:
        pass
    if not c:
        try:
            c = int(os.environ.get("COLUMNS") or 0)
        except ValueError:
            c = 0
    if not l:
        try:
            l = int(os.environ.get("LINES") or 0)
        except ValueError:
            l = 0
    return c or 80, l or 24


def source():
    """现在这个尺寸是哪来的：env / conf / auto"""
    if os.environ.get("CB_W", "").isdigit():
        return "env"
    if _read_conf():
        return "conf"
    return "auto"


def size():
    """返回 (列, 行)，已经夹到合理范围"""
    a, b = _auto()
    conf = _read_conf() or (0, 0)

    env_w = os.environ.get("CB_W", "")
    env_h = os.environ.get("CB_H", "")
    c = int(env_w) if env_w.isdigit() else (conf[0] or a)
    l = int(env_h) if env_h.isdigit() else (conf[1] or b)

    c = max(MIN_W, min(c, SANITY_MAX))
    l = max(MIN_H, min(l, SANITY_MAX))
    return c, l


# 导入时快照一次。命令都是一次性进程，跑完就退出，不需要动态刷新。
W, H = size()


def anim_size():
    """动画类命令该用多大：宽度封顶 ANIM_MAX_W，高度留一行给提示/换行"""
    return min(W - 1, ANIM_MAX_W), max(6, H - 2)


if __name__ == "__main__":
    print("列 = %d   行 = %d   来源 = %s" % (W, H, source()))
    print("动画可用 = %d × %d" % anim_size())
