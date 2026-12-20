#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bad Apple!! —— a-shell 终端字符动画

用法（装好后）：
    ba                  # 全屏播放
    ba --fps 24         # 改帧率
    ba --width 80       # 限制宽度（字符数）
    ba --no-audio       # 静音
    ba --rebuild        # 强制重新转换视频帧

需要：ffmpeg（pkg install ffmpeg）、a-Shell 自带的 play 命令。
"""

import os
import sys
import time
import shutil
import subprocess

VIDEO = "badapple.mp4"
RAW = "badapple_frames.raw"
RAW_META = "badapple_frames.meta"
AUDIO_M4A = "badapple.m4a"
AUDIO_WAV = "badapple.wav"

FPS = 20
MAX_WIDTH = 107
VIDEO_ASPECT = 4 / 3
CHAR_WIDTH_TO_HEIGHT = 1 / 2          # 终端字符大约高是宽的 2 倍

# 从暗到亮：高密度字符映射（共 71 级）
CHARS = " .'`^\",:;Il!i~+_-?][}{1)(|\\/*tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
_LUT = bytes(
    ord(CHARS[min(len(CHARS) - 1, p * (len(CHARS) - 1) // 255)])
    for p in range(256)
)

CLEAR_HOME = b"\033[2J\033[H"
HOME = b"\033[H"
CLEAR_TAIL = b"\033[J"
HIDE_CURSOR = b"\033[?25l"
SHOW_CURSOR = b"\033[?25h"


def die(msg):
    print(msg)
    if sys.stdin is not None and sys.stdin.isatty():
        try:
            input("按回车退出...")
        except (EOFError, KeyboardInterrupt):
            pass
    sys.exit(1)


def parse_args(argv):
    opts = {"fps": FPS, "width": MAX_WIDTH, "audio": True, "rebuild": False,
            "test": 0, "sync": 0.0}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("-h", "--help"):
            print(__doc__.strip())
            sys.exit(0)
        elif a == "--fps" and i + 1 < len(argv):
            opts["fps"] = max(1, min(60, int(argv[i + 1])))
            i += 1
        elif a == "--width" and i + 1 < len(argv):
            opts["width"] = max(20, int(argv[i + 1]))
            i += 1
        elif a == "--no-audio":
            opts["audio"] = False
        elif a == "--rebuild":
            opts["rebuild"] = True
        elif a == "--sync" and i + 1 < len(argv):
            opts["sync"] = float(argv[i + 1])   # 正数=画面提前，负数=画面延后
            i += 1
        elif a == "--test" and i + 1 < len(argv):
            opts["test"] = int(argv[i + 1])      # 只播 N 帧，用于自检
            i += 1
        i += 1
    return opts


def terminal_size():
    """返回终端可用字符列数/行数。a-Shell 里 shutil 能拿到真实尺寸。"""
    # 优先用总控 cbterm（term 100 30 能强制），没有就自己量
    try:
        sys.path.insert(0, os.path.join(os.path.expanduser("~"), "Documents", "eggs"))
        import cbterm
        c, l = cbterm.size()
        return max(20, c), max(8, l)
    except Exception:
        pass
    try:
        size = shutil.get_terminal_size(fallback=(MAX_WIDTH, 40))
        cols, rows = size.columns, size.lines
    except Exception:
        cols, rows = MAX_WIDTH, 40
    if cols <= 0:
        cols = MAX_WIDTH
    if rows <= 0:
        rows = 40
    return cols, rows


def pick_size(max_width):
    """按 4:3 原比例 + 字符 1:2 宽高比算出 (宽, 高)，并夹在终端可见范围内。"""
    cols, rows = terminal_size()
    width = min(max_width, cols)
    height = int(round(width * CHAR_WIDTH_TO_HEIGHT / VIDEO_ASPECT))  # width*3/8
    usable_rows = max(8, rows - 1)          # 留最后一行给提示文字
    if height > usable_rows:
        height = usable_rows
        width = int(height * VIDEO_ASPECT / CHAR_WIDTH_TO_HEIGHT)       # height*8/3
    width = max(20, min(width, cols))
    height = max(8, min(height, usable_rows))
    return width, height


def read_meta():
    try:
        with open(RAW_META, "r", encoding="utf-8") as f:
            parts = f.read().split()
        return tuple(int(p) for p in parts[:4])
    except Exception:
        return None


def write_meta(width, height, fps, stamp):
    try:
        with open(RAW_META, "w", encoding="utf-8") as f:
            f.write(f"{width} {height} {fps} {stamp}\n")
    except OSError:
        pass


def video_stamp():
    st = os.stat(VIDEO)
    return int(st.st_size) ^ int(st.st_mtime)


def convert(width, height, fps, rebuild=False):
    """用 ffmpeg 把视频抽成 gray 原始帧。返回 (帧数, 帧字节数)。"""
    frame_size = width * height
    stamp = video_stamp()

    if not rebuild and os.path.isfile(RAW) and read_meta() == (width, height, fps, stamp):
        total = os.path.getsize(RAW) // frame_size
        if total > 0:
            print(f"复用已转换的帧缓存：{total} 帧（{width}×{height} @ {fps}fps）")
            print("（想重新转换就加 --rebuild）")
            return total, frame_size

    print("正在转换视频帧，请稍候……（设备上大约 1–2 分钟）")
    print(f"字符尺寸：{width} × {height}（保持 4:3 视觉比例），帧率：{fps} FPS")
    print("下面是 ffmpeg 的进度，滚动很快是正常的：\n")

    cmd = [
        "ffmpeg", "-y", "-nostdin", "-hide_banner",
        "-loglevel", "warning", "-stats",
        "-i", VIDEO,
        "-map", "0:v:0",
        "-vf", f"fps={fps},scale={width}:{height}:flags=bicubic,format=gray",
        "-pix_fmt", "gray",
        "-f", "rawvideo",
        RAW,
    ]
    # 不捕获输出，让 ffmpeg 自己的进度行直接显示在终端上
    result = subprocess.run(cmd)
    if result.returncode != 0:
        # 失败时再跑一次并捕获错误，方便看清原因
        detail = subprocess.run(cmd, stdout=subprocess.DEVNULL,
                                stderr=subprocess.PIPE, text=True)
        die("FFmpeg 转换失败：\n" + (detail.stderr or "（没有详细错误信息）"))

    if not os.path.isfile(RAW) or os.path.getsize(RAW) < frame_size:
        die("错误：转换结果为空或不足一帧。")

    total = os.path.getsize(RAW) // frame_size
    write_meta(width, height, fps, stamp)
    print(f"\n转换完成：{total} 帧。")
    return total, frame_size


def prepare_audio():
    """把视频音轨抽成 a-Shell 的 play 能播的格式，返回路径或 None。"""
    if os.path.isfile(AUDIO_M4A):
        return AUDIO_M4A
    if os.path.isfile(AUDIO_WAV):
        return AUDIO_WAV

    print("正在抽取音轨……")
    # 先试 m4a（体积小，a-Shell 的 play 支持）
    for cmd, out in (
        (["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", VIDEO,
          "-vn", "-c:a", "aac", "-b:a", "128k", AUDIO_M4A], AUDIO_M4A),
        (["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", VIDEO,
          "-vn", "-ac", "1", "-ar", "22050", "-c:a", "pcm_s16le", AUDIO_WAV],
         AUDIO_WAV),
    ):
        try:
            r = subprocess.run(cmd, stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL)
            if r.returncode == 0 and os.path.isfile(out) and os.path.getsize(out) > 1024:
                return out
        except Exception:
            pass
        if os.path.isfile(out) and os.path.getsize(out) <= 1024:
            os.remove(out)
    print("提示：音轨抽取失败，将只播放字符动画。")
    return None


def start_audio(audio_path):
    play_cmd = shutil.which("play")
    if not play_cmd:
        print("提示：找不到 play 命令，将只播放字符动画。")
        return None
    try:
        proc = subprocess.Popen(
            [play_cmd, audio_path],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        time.sleep(0.35)          # 等播放器启动，尽量和画面同步
        if proc.poll() not in (None, 0):
            print("提示：play 启动后立刻退出了，可能不支持这个音频格式，"
                  "先只放画面。可运行 pkg install ffmpeg 后重试。")
            return None
        return proc
    except Exception as exc:
        print("音频启动失败：", exc)
        return None


def play(total, frame_size, fps, audio_proc, test_frames=0, sync=0.0):
    delay = 1.0 / fps
    out = sys.stdout.buffer

    with open(RAW, "rb") as raw:
        out.write(CLEAR_HOME + HIDE_CURSOR)
        out.flush()

        t0 = time.perf_counter() - sync    # sync>0 时画面抢跑，抵消音频启动延迟
        i = 0
        shown = 0
        width, height = read_size()
        while i < total:
            # 落后了就跳帧，保证画面和音频不会越跑越偏
            want = int((time.perf_counter() - t0) * fps)
            if want > i:
                skip = min(want - i, total - i)
                raw.seek(skip * frame_size, 1)
                i += skip
                if i >= total:
                    break

            frame = raw.read(frame_size)
            if len(frame) != frame_size:
                break

            body = b"\n".join(
                frame[y * width:(y + 1) * width].translate(_LUT)
                for y in range(height)
            )
            out.write(HOME + body + CLEAR_TAIL)
            out.flush()

            i += 1
            shown += 1
            if test_frames and shown >= test_frames:
                print("\n[自检] 已渲染 %d 帧" % shown)
                return

            remaining = t0 + i * delay - time.perf_counter()
            if remaining > 0:
                time.sleep(remaining)

    out.write(b"\n")
    out.flush()
    print("播放结束，已停在最后一帧。")


_CUR_SIZE = (0, 0)


def read_size():
    return _CUR_SIZE


def main():
    global _CUR_SIZE
    opts = parse_args(sys.argv[1:])

    if not os.path.isfile(VIDEO):
        die("错误：找不到 badapple.mp4\n请把 badapple.mp4 和本脚本放在同一目录"
            "（通常是 a-Shell 的 ~/Documents）。")

    if shutil.which("ffmpeg") is None:
        die("错误：找不到 ffmpeg。\n请先运行：pkg install ffmpeg")

    width, height = pick_size(opts["width"])
    _CUR_SIZE = (width, height)
    if width < opts["width"]:
        print(f"提示：终端宽度只有 {terminal_size()[0]} 列，"
              f"已自动缩小到 {width}×{height} 字符。")

    total, frame_size = convert(width, height, opts["fps"], opts["rebuild"])

    audio_proc = None
    if opts["audio"] and not opts["test"]:
        audio_path = prepare_audio()
        if audio_path:
            print(f"音频：{audio_path}，开始播放。结束后停在最后一帧，Ctrl+C 可提前停止。")
            audio_proc = start_audio(audio_path)
        else:
            print("即将播放（无音频），Ctrl+C 可提前停止。")
    elif opts["test"]:
        print(f"[自检] 渲染 {opts['test']} 帧……")

    try:
        play(total, frame_size, opts["fps"], audio_proc, opts["test"], opts["sync"])
    except KeyboardInterrupt:
        print("\n已手动停止播放。")
    finally:
        if audio_proc is not None and audio_proc.poll() is None:
            audio_proc.terminate()
            try:
                audio_proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                audio_proc.kill()
        sys.stdout.buffer.write(SHOW_CURSOR)
        sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
