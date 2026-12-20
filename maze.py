#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""极光迷宫 —— a-shell 终端小游戏

用法（装好后）：
    maze            # 自动判断：能单键就用单键，否则用「输入指令」

操作：W/A/S/D 移动　R 重开　L 调大小　Q 或回车 退出
"""

import os
import sys
import random
from collections import deque

try:
    import termios
    import tty
    HAVE_TERMIOS = True
except ImportError:          # 某些 iOS 版 Python 没有 termios
    HAVE_TERMIOS = False

E = "\033"

C_BORDER = "\033[38;5;238m"
C_PLAYER = "\033[38;5;117;1m"
C_GOAL = "\033[38;5;221;1m"
C_WIN = "\033[38;5;118;1m"
C_TITLE = "\033[38;5;117m"
C_TIP = "\033[38;5;250m"
RST = "\033[0m"


def sz():
    # 优先用总控 cbterm（可以 term 100 30 强制），没有就自己量
    try:
        import cbterm
        return cbterm.size()
    except Exception:
        pass
    try:
        s = os.get_terminal_size()
        return s.columns, s.lines
    except Exception:
        return 44, 32


def clamp(cw, ch):
    c, l = sz()
    mw = max(11, ((c - 2) // 2) * 2 + 1)
    mh = max(9, ((l - 5) // 2) * 2 + 1)
    return max(4, min(cw, (mw - 1) // 2)), max(3, min(ch, (mh - 1) // 2))


def make(cw, ch):
    W, H = cw * 2 + 1, ch * 2 + 1
    g = [["#"] * W for _ in range(H)]
    vis = [[0] * W for _ in range(H)]
    st = [(1, 1)]
    vis[1][1] = 1
    g[1][1] = " "
    dirs = ((0, -2), (0, 2), (-2, 0), (2, 0))
    while st:
        x, y = st[-1]
        nb = []
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 < nx < W - 1 and 0 < ny < H - 1 and not vis[ny][nx]:
                nb.append((nx, ny, dx // 2, dy // 2))
        if nb:
            nx, ny, mx, my = random.choice(nb)
            g[y + my][x + mx] = " "
            g[ny][nx] = " "
            vis[ny][nx] = 1
            st.append((nx, ny))
        else:
            st.pop()
    q = deque([(1, 1)])
    d = {(1, 1): 0}
    goal = (1, 1)
    while q:
        x, y = q.popleft()
        if d[(x, y)] > d[goal]:
            goal = (x, y)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and g[ny][nx] == " " and (nx, ny) not in d:
                d[(nx, ny)] = d[(x, y)] + 1
                q.append((nx, ny))
    return g, W, H, goal


def draw(g, W, H, px, py, gx, gy, steps, msg, won, instant=True):
    out = [E + "[H" + E + "[J"]
    out.append(f"{C_TITLE}+-- 极光迷宫 {W}x{H} | 步数:{steps} --+{RST}\033[K")
    for y in range(H):
        row = []
        for x in range(W):
            if (x, y) == (px, py):
                row.append(C_PLAYER + "@" + RST)
            elif (x, y) == (gx, gy):
                row.append((C_WIN + "*" if won else C_GOAL + "$") + RST)
            elif g[y][x] == "#":
                row.append(C_BORDER + "#" + RST)
            else:
                row.append(" ")
        out.append("".join(row) + "\033[K")
    keys = "WASD即时移动" if instant else "输入 w/a/s/d 回车"
    tip = (f"通关! 步数:{steps} | R重开 | Q退出" if won
           else (msg or f"{keys} | R重开 | L调大小 | Q退出"))
    out.append(f"{C_TITLE}+-- {C_TIP}{tip}{C_TITLE} --+{RST}\033[K")
    sys.stdout.write("\n".join(out))
    sys.stdout.flush()


def do_move(c, px, py, g, W, H, steps, goal, won):
    """返回 (px, py, steps, won, msg)"""
    dx, dy = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}[c]
    nx, ny = px + dx, py + dy
    if 0 <= nx < W and 0 <= ny < H and g[ny][nx] == " ":
        px, py, steps = nx, ny, steps + 1
        won = (px, py) == goal
        return px, py, steps, won, ""
    return px, py, steps, won, "撞墙!"


def ask_size(cw, ch):
    ans = input("大小 1小/2中/3大 或 宽x高(如 25x15): ").strip().lower()
    if ans == "1":
        cw, ch = 5, 4
    elif ans == "2":
        cw, ch = 10, 6
    elif ans == "3":
        cw, ch = 15, 8
    elif "x" in ans:
        try:
            a, b = ans.split("x", 1)
            cw, ch = (int(a) - 1) // 2, (int(b) - 1) // 2
        except Exception:
            pass
    return clamp(cw, ch)


def play_instant(cw, ch):
    """单键模式：需要真 tty + termios"""
    g, W, H, goal = make(cw, ch)
    px, py, steps, won, msg = 1, 1, 0, False, ""
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    tty.setcbreak(fd)
    sys.stdout.write(E + "[?25l")
    draw(g, W, H, px, py, goal[0], goal[1], steps, msg, won, instant=True)
    while True:
        b = os.read(fd, 1)
        if not b:
            continue
        c = b.decode("latin1").lower()
        if c in ("\r", "\n", "\x03", "q"):
            break
        if c == "r":
            g, W, H, goal = make(cw, ch)
            px, py, steps, won, msg = 1, 1, 0, False, "已重新生成"
        elif c == "l":
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
            sys.stdout.write(E + "[?25h" + E + "[K\n")
            sys.stdout.flush()
            cw, ch = ask_size(cw, ch)
            g, W, H, goal = make(cw, ch)
            px, py, steps, won = 1, 1, 0, False
            msg = f"已设为 {W}x{H}"
            tty.setcbreak(fd)
            sys.stdout.write(E + "[?25l")
        elif c in "wasd" and not won:
            px, py, steps, won, msg = do_move(c, px, py, g, W, H, steps, goal, won)
        draw(g, W, H, px, py, goal[0], goal[1], steps, msg, won, instant=True)


def play_line(cw, ch):
    """降级模式：一条一条输入指令（没有 tty 也能玩）"""
    g, W, H, goal = make(cw, ch)
    px, py, steps, won, msg = 1, 1, 0, False, ""
    while True:
        draw(g, W, H, px, py, goal[0], goal[1], steps, msg, won, instant=False)
        try:
            cmd = input("\n指令 w/a/s/d，r 重开，l 改大小，q 退出 > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if cmd in ("q", "", "\x03"):
            break
        if cmd == "r":
            g, W, H, goal = make(cw, ch)
            px, py, steps, won, msg = 1, 1, 0, False, "已重新生成"
        elif cmd == "l":
            cw, ch = ask_size(cw, ch)
            g, W, H, goal = make(cw, ch)
            px, py, steps, won, msg = 1, 1, 0, False, f"已设为 {W}x{H}"
        elif cmd in ("w", "a", "s", "d"):
            if won:
                msg = "已经通关了，按 r 再来一局"
            else:
                px, py, steps, won, msg = do_move(cmd, px, py, g, W, H, steps, goal, won)


def main():
    cw, ch = clamp(15, 8)
    instant = HAVE_TERMIOS and sys.stdin.isatty()
    try:
        if instant:
            try:
                play_instant(cw, ch)
            except Exception:
                # 某些环境下 tcgetattr 会失败，安静降级
                instant = False
                play_line(cw, ch)
        else:
            play_line(cw, ch)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(E + "[?25h" ""
                          + E + "[0m\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
