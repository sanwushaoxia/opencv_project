"""第 13 课：用 VideoWriter / VideoCapture 生成并读取一段短视频。

本课重要接口
------------

cv2.VideoWriter_fourcc(*code)
    构造四字符编码标识，常用 "mp4v"（MP4）、"XVID"（AVI）。
    示例：fourcc = cv2.VideoWriter_fourcc(*"mp4v")

cv2.VideoWriter(filename, fourcc, fps, frameSize)
    创建视频写入器。frameSize 为 (宽, 高)；须与每帧尺寸一致。
    示例：writer = cv2.VideoWriter("out.mp4", fourcc, 20, (480, 320))
    写入：writer.write(frame)；结束：writer.release()

cv2.VideoCapture(index_or_path)
    打开摄像头（0 为默认）或视频文件。
    示例：cap = cv2.VideoCapture("video.mp4")  或  cv2.VideoCapture(0)

cap.read()
    读取下一帧，返回 (success, frame)。success=False 表示结束或失败。
    示例：
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            # 处理 frame ...

cap.release()  /  writer.release()
    释放资源，程序结束前务必调用。

实时预览常用组合：
    cv2.imshow("win", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break
    cv2.destroyAllWindows()
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import ASSETS_DIR, OUTPUT_DIR, print_header, put_cn_text, show_panel


def run() -> None:
    print_header(
        "13",
        "视频读写",
        [
            "视频就是连续的图像。VideoWriter 一帧帧写，VideoCapture 一帧帧读。",
            "本课先合成一段弹跳小球，再逐帧做 Canny，不依赖摄像头。",
            "如果本机有摄像头，可用 cv2.VideoCapture(0) 打开它（按 q 退出）。",
        ],
    )

    w, h, fps, n = 480, 320, 20, 40
    src_path = ASSETS_DIR / "bounce.mp4"
    dst_path = OUTPUT_DIR / "bounce_canny.mp4"

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(src_path), fourcc, fps, (w, h))
    if not writer.isOpened():
        print("  当前环境写不出 mp4，改为只保存关键帧。")
        _save_keyframes_only(w, h, n)
        return

    x, y, vx, vy, r = 80, 60, 9, 7, 22
    frames = []
    for i in range(n):
        frame = np.full((h, w, 3), (46, 40, 36), dtype=np.uint8)
        cv2.rectangle(frame, (16, 16), (w - 16, h - 16), (90, 90, 90), 2)
        x += vx
        y += vy
        if x - r < 16 or x + r > w - 16:
            vx = -vx
            x += vx
        if y - r < 16 or y + r > h - 16:
            vy = -vy
            y += vy
        cv2.circle(frame, (x, y), r, (40, 90, 230), -1)
        frame = put_cn_text(frame, f"帧 {i + 1}/{n}", (24, 24), (230, 230, 230), 20)
        writer.write(frame)
        if i % 10 == 0:
            frames.append(frame.copy())
    writer.release()

    cap = cv2.VideoCapture(str(src_path))
    out = cv2.VideoWriter(str(dst_path), fourcc, fps, (w, h))
    processed = []
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        edges = cv2.Canny(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), 60, 160)
        vis = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        vis = put_cn_text(vis, "逐帧 Canny", (24, 24), (0, 255, 255), 20)
        out.write(vis)
        if idx % 10 == 0:
            processed.append(vis)
        idx += 1
    cap.release()
    out.release()
    print(f"  原视频: {src_path}")
    print(f"  处理后: {dst_path}（共 {idx} 帧）")

    items = []
    for i, (a, b) in enumerate(zip(frames, processed)):
        items.append((f"原视频 第 {i * 10 + 1} 帧", a))
        items.append((f"Canny 第 {i * 10 + 1} 帧", b))
    show_panel("13", "视频读写", items or [("无帧", np.zeros((100, 100, 3), np.uint8))])


def _save_keyframes_only(w: int, h: int, n: int) -> None:
    x, y, vx, vy, r = 80, 60, 9, 7, 22
    items = []
    for i in range(0, n, 10):
        frame = np.full((h, w, 3), (46, 40, 36), dtype=np.uint8)
        px = x + vx * i
        py = y + vy * i
        cv2.circle(frame, (px % (w - 60) + 30, py % (h - 60) + 30), r, (40, 90, 230), -1)
        items.append((f"合成帧 {i + 1}", frame))
    show_panel("13", "视频读写_仅关键帧", items)
