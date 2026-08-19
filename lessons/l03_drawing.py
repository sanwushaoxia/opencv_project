"""第 03 课：画线、矩形、圆、多边形和文字。

本课重要接口
------------

cv2.line(img, pt1, pt2, color, thickness)
    画直线。pt1/pt2 为 (x, y) 坐标，color 为 BGR 三元组。
    示例：cv2.line(canvas, (40, 80), (240, 80), (40, 40, 200), 3)

cv2.arrowedLine(img, pt1, pt2, color, thickness, tipLength=0.1)
    画带箭头的线段，tipLength 控制箭头大小比例。
    示例：cv2.arrowedLine(canvas, (40, 130), (240, 180), (200, 90, 30), 3)

cv2.rectangle(img, pt1, pt2, color, thickness)
    画矩形。thickness=-1 表示填充，正数为边框线宽。
    示例：cv2.rectangle(canvas, (280, 50), (430, 180), (30, 160, 60), -1)

cv2.circle(img, center, radius, color, thickness)
    画圆。center 为 (x, y)；thickness=-1 填充。
    示例：cv2.circle(canvas, (120, 300), 55, (220, 80, 40), 3)

cv2.ellipse(img, center, axes, angle, startAngle, endAngle, color, thickness)
    画椭圆。axes 为 (长轴半长, 短轴半长)；angle 为旋转角（度）。
    示例：cv2.ellipse(canvas, (430, 300), (70, 40), 25, 0, 360, color, 3)

cv2.polylines(img, pts, isClosed, color, thickness)
    画折线/多边形。pts 为轮廓点列表；isClosed=True 闭合。
    示例：cv2.polylines(canvas, [poly], True, (0, 128, 255), 3)

cv2.putText(img, text, org, fontFace, fontScale, color, thickness)
    绘制英文文字（Hershey 字体）。org 为左下角坐标。
    示例：cv2.putText(canvas, "Hello", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0), 2)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import print_header, put_cn_text, show_panel


def run() -> None:
    print_header(
        "03",
        "绘图",
        [
            "绘图坐标是 (x, y)，和像素访问 img[y, x] 刚好相反。",
            "thickness 为 -1 表示填充；正数表示线宽。",
            "OpenCV 自带 Hershey 字体只支持英文，中文用 Pillow 画。",
        ],
    )

    canvas = np.full((480, 640, 3), 245, dtype=np.uint8)
    cv2.rectangle(canvas, (20, 20), (620, 460), (210, 210, 210), 2)

    cv2.line(canvas, (40, 80), (240, 80), (40, 40, 200), 3)
    cv2.arrowedLine(canvas, (40, 130), (240, 180), (200, 90, 30), 3, tipLength=0.12)
    cv2.rectangle(canvas, (280, 50), (430, 180), (30, 160, 60), 3)
    cv2.rectangle(canvas, (460, 50), (600, 180), (30, 160, 60), -1)
    cv2.circle(canvas, (120, 300), 55, (220, 80, 40), 3)
    cv2.circle(canvas, (260, 300), 55, (220, 80, 40), -1)
    cv2.ellipse(canvas, (430, 300), (70, 40), 25, 0, 360, (180, 40, 180), 3)

    poly = np.array([[520, 360], [600, 250], [540, 230], [500, 280]], dtype=np.int32)
    cv2.polylines(canvas, [poly], isClosed=True, color=(0, 128, 255), thickness=3)

    canvas = put_cn_text(canvas, "直线 / 箭头", (40, 40), (20, 20, 20), 20)
    canvas = put_cn_text(canvas, "矩形：空心 vs 填充", (280, 20), (20, 20, 20), 20)
    canvas = put_cn_text(canvas, "圆 / 椭圆 / 多边形", (80, 400), (20, 20, 20), 22)
    cv2.putText(canvas, "cv2.putText", (400, 430), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (80, 80, 80), 2)

    blank = np.full((480, 640, 3), 40, dtype=np.uint8)
    for i in range(8):
        color = (int(40 + i * 25), int(80 + i * 15), 255 - i * 20)
        cv2.circle(blank, (80 + i * 70, 240), 28 + i * 4, color, -1)
    blank = put_cn_text(blank, "用循环也能画出图案", (40, 40), (230, 230, 230), 24)

    show_panel("03", "绘图", [("基本图形", canvas), ("循环画圆", blank)])
