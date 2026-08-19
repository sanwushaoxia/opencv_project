"""第 04 课：缩放、旋转、翻转、仿射变换。

本课重要接口
------------

cv2.resize(src, dsize, fx=, fy=, interpolation)
    缩放图像。dsize 为目标 (宽, 高)；也可用 fx/fy 按比例缩放。
    缩小推荐 INTER_AREA，放大推荐 INTER_LINEAR，像素风用 INTER_NEAREST。
    示例：small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

cv2.getRotationMatrix2D(center, angle, scale)
    生成 2×3 旋转矩阵。center 为 (x, y)；angle 为逆时针角度（度）。
    示例：M = cv2.getRotationMatrix2D((w//2, h//2), 45, 1.0)

cv2.warpAffine(src, M, dsize, borderValue=)
    对图像做仿射变换（旋转、平移、缩放组合）。dsize 为输出 (宽, 高)。
    示例：rotated = cv2.warpAffine(img, M, (w, h), borderValue=(30, 30, 30))

cv2.flip(src, flipCode)
    翻转图像。0=上下翻转，1=左右翻转，-1=同时翻转。
    示例：flipped = cv2.flip(img, 1)

cv2.getAffineTransform(src_pts, dst_pts)
    由三对对应点计算 2×3 仿射矩阵（每点 shape 为 (3, 2)）。
    示例：M = cv2.getAffineTransform(src, dst)
"""

from __future__ import annotations

import cv2
import numpy as np

from lessons.common import load_scene, print_header, show_panel


def run() -> None:
    print_header(
        "04",
        "几何变换",
        [
            "resize 可按比例或指定宽高；放大常用 INTER_LINEAR，缩小常用 INTER_AREA。",
            "旋转用 getRotationMatrix2D 得到 2x3 矩阵，再交给 warpAffine。",
            "翻转：0 上下、1 左右、-1 先上下再左右。",
        ],
    )

    img = load_scene()
    h, w = img.shape[:2]

    small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    # 把缩小图画回原尺寸，方便对比插值
    nearest = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
    linear = cv2.resize(small, (w, h), interpolation=cv2.INTER_LINEAR)

    center = (w // 2, h // 2)
    m45 = cv2.getRotationMatrix2D(center, 45, 1.0)
    rotated = cv2.warpAffine(img, m45, (w, h), borderValue=(30, 30, 30))

    flipped = cv2.flip(img, 1)

    src = np.float32([[78, 168], [248, 168], [78, 388]])
    dst = np.float32([[40, 120], [300, 80], [90, 420]])
    m_affine = cv2.getAffineTransform(src, dst)
    warped = cv2.warpAffine(img, m_affine, (w, h), borderValue=(30, 30, 30))

    show_panel(
        "04",
        "几何变换",
        [
            ("原图", img),
            ("缩小后再用最近邻放大（块状）", nearest),
            ("缩小后再线性放大（更平滑）", linear),
            ("绕中心旋转 45°", rotated),
            ("左右翻转", flipped),
            ("三点仿射（房子被拉斜）", warped),
        ],
    )
