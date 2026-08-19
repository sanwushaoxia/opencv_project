"""第 01 课：图像读写、像素坐标、ROI 裁剪。

本课重要接口
------------

cv2.imread(path, flags=cv2.IMREAD_COLOR)
    从文件读取图像，返回 numpy 数组（H×W×C）。彩色图默认 BGR 三通道。
    示例：img = cv2.imread("photo.jpg")

cv2.imwrite(path, img)
    把图像数组写入文件，成功返回 True。
    示例：cv2.imwrite("out.png", img)

img.shape / img.dtype
    shape 返回 (高, 宽, 通道数)；dtype 常见为 uint8（0–255）。
    示例：h, w, c = img.shape

img[y, x]  /  img[y1:y2, x1:x2]
    访问单个像素或 ROI 区域。注意：先行后列，与绘图坐标 (x, y) 相反。
    彩色像素为 (B, G, R) 三元组；切片得到子图，建议 .copy() 避免修改原图。
    示例：b, g, r = img[100, 200]；roi = img[50:150, 80:200].copy()

cv2.cvtColor(src, code)
    色彩空间转换。本课用 COLOR_BGR2GRAY 转灰度。
    示例：gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

img.copy()
    深拷贝图像，后续绘制或修改不影响原图。
    示例：marked = img.copy()
"""

from __future__ import annotations

import cv2

from lessons.common import load_scene, print_header, show_panel


def run() -> None:
    print_header(
        "01",
        "图像读写与基本操作",
        [
            "OpenCV 读到的彩色图是 BGR，不是 RGB。",
            "坐标是 img[y, x]，行在前、列在后，和日常说的 (x, y) 相反。",
            "ROI（感兴趣区域）就是对数组做切片：img[y1:y2, x1:x2]。",
        ],
    )

    img = load_scene()
    h, w, c = img.shape
    print(f"  尺寸: 宽={w}, 高={h}, 通道={c}")
    print(f"  数据类型: {img.dtype}（常见 uint8，像素范围 0–255）")

    # 读取屋子附近一个像素，观察 B/G/R
    y, x = 300, 160
    b, g, r = img[y, x]
    print(f"  像素 img[{y}, {x}] = B:{b} G:{g} R:{r}")

    house = img[168:388, 78:248].copy()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    marked = img.copy()
    cv2.rectangle(marked, (78, 168), (248, 388), (0, 255, 255), 2)

    show_panel(
        "01",
        "图像读写",
        [
            ("原图 scene.png", img),
            ("标出房屋 ROI", marked),
            ("裁剪后的房屋", house),
            ("转成灰度图", gray),
        ],
    )
