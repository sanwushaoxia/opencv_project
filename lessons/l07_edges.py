"""第 07 课：Sobel、Laplacian、Canny 边缘检测。

本课重要接口
------------

cv2.Sobel(src, ddepth, dx, dy, ksize)
    Sobel 梯度算子。dx/dy 为 x/y 方向求导阶数（0 或 1）；ksize 核大小（1/3/5/7）。
    输出可能为 float，需 convertScaleAbs 转 8 位显示。
    示例：sobelx = cv2.Sobel(blur, cv2.CV_64F, 1, 0, ksize=3)

cv2.convertScaleAbs(src, alpha=1, beta=0)
    线性变换并取绝对值，常用于把梯度图映射到 0–255。
    示例：sobelx_abs = cv2.convertScaleAbs(sobelx)

cv2.addWeighted(src1, alpha, src2, beta, gamma)
    加权融合两幅图。本课用于合并 Sobel X 与 Y。
    示例：sobel = cv2.addWeighted(sobelx_abs, 0.5, sobely_abs, 0.5, 0)

cv2.Laplacian(src, ddepth, ksize)
    拉普拉斯算子，检测二阶导数（边缘与噪声都敏感）。
    示例：lap = cv2.convertScaleAbs(cv2.Laplacian(blur, cv2.CV_64F, ksize=3))

cv2.Canny(image, threshold1, threshold2)
    Canny 边缘检测（最常用）。threshold1 为低阈值，threshold2 为高阈值。
    低阈值越小边缘越多；两阈值比例通常 1:2 或 1:3。
    示例：edges = cv2.Canny(blur, 50, 150)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import load_scene, print_header, show_panel


def run() -> None:
    print_header(
        "07",
        "边缘检测",
        [
            "边缘 = 亮度变化快的地方。Sobel 分别看水平和垂直梯度。",
            "Laplacian 对二阶导数敏感，噪声也会被放大。",
            "Canny 是常用组合拳：模糊 → 梯度 → 非极大值抑制 → 双阈值滞后。",
        ],
    )

    img = load_scene()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 1.2)

    sobelx = cv2.Sobel(blur, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(blur, cv2.CV_64F, 0, 1, ksize=3)
    sobelx_abs = cv2.convertScaleAbs(sobelx)
    sobely_abs = cv2.convertScaleAbs(sobely)
    sobel = cv2.addWeighted(sobelx_abs, 0.5, sobely_abs, 0.5, 0)

    lap = cv2.convertScaleAbs(cv2.Laplacian(blur, cv2.CV_64F, ksize=3))
    canny_loose = cv2.Canny(blur, 50, 150)
    canny_tight = cv2.Canny(blur, 80, 200)

    overlay = img.copy()
    overlay[canny_tight > 0] = (0, 255, 255)

    show_panel(
        "07",
        "边缘检测",
        [
            ("灰度", gray),
            ("Sobel X（竖边更明显）", sobelx_abs),
            ("Sobel Y（横边更明显）", sobely_abs),
            ("Sobel 合成", sobel),
            ("Laplacian", lap),
            ("Canny 50 / 150", canny_loose),
            ("Canny 80 / 200", canny_tight),
            ("Canny 叠在原图上", overlay),
        ],
    )
