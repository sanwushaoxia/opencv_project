# OpenCV 入门实验室

面向初学者的 OpenCV 动手练习项目。每一课对应 `lessons/` 下的一个脚本，用程序生成的示例图演示常见 API，并把对比结果保存到 `output/`，方便在没有图形界面的环境里学习。

## 快速开始

### 1. 安装依赖

**pip（推荐）**

```bash
cd opencv_learning
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**conda**

```bash
conda create -n opencv_learning -c conda-forge python>=3.10 opencv>=4.8 numpy>=1.24 pillow>=10
conda activate opencv_learning
```

### 2. 运行某一课

在项目根目录下执行（把 `l01_image_io` 换成你想运行的模块名）：

```bash
python -c "from lessons.l01_image_io import run; run()"
```

### 3. 查看结果

- 终端会打印本课要点和中间数值（如像素值、Otsu 阈值、轮廓面积等）。
- 拼图结果自动保存到 `output/`，例如 `output/01_图像读写.png`。
- 若本机有图形界面（`DISPLAY` 或 `WAYLAND_DISPLAY` 已设置），还会弹出窗口；按任意键关闭后继续。

## 项目结构

```
opencv_learning/
├── lessons/              # 各课脚本
│   ├── common.py         # 共用工具：中文标注、拼图展示、路径
│   ├── demo_images.py    # 自动生成示例图（scene / shapes / document）
│   ├── l01_image_io.py   # 第 01 课 …
│   └── …
├── assets/               # 运行时自动生成的示例素材（首次运行后创建）
├── output/               # 各课运行结果（拼图、视频等）
├── requirements.txt
└── README.md
```

## 课程一览

| 编号 | 脚本 | 主题 | 你会学到 |
|:---:|------|------|----------|
| 01 | `l01_image_io.py` | 图像读写与基本操作 | `imread` / `imwrite`、`shape`、像素访问 `img[y,x]`、ROI 切片、转灰度 |
| 02 | `l02_color_spaces.py` | 色彩空间 | BGR ↔ RGB ↔ HSV ↔ 灰度、`split` / `inRange`、按颜色抠图 |
| 03 | `l03_drawing.py` | 绘图 | `line`、`rectangle`、`circle`、`ellipse`、`polylines`、`putText` |
| 04 | `l04_transforms.py` | 几何变换 | `resize` 插值、`getRotationMatrix2D`、`warpAffine`、`flip`、仿射变换 |
| 05 | `l05_filtering.py` | 图像滤波 | 均值 / 高斯 / 中值 / 双边滤波、自定义卷积核锐化、椒盐噪声 |
| 06 | `l06_thresholding.py` | 阈值分割 | 固定阈值、Otsu 自动阈值、自适应阈值（光照不均场景） |
| 07 | `l07_edges.py` | 边缘检测 | Sobel 梯度、Laplacian、Canny 双阈值、边缘叠加 |
| 08 | `l08_morphology.py` | 形态学操作 | 腐蚀 / 膨胀、开运算 / 闭运算、形态学梯度 |
| 09 | `l09_contours.py` | 轮廓检测 | `findContours`、`drawContours`、`boundingRect`、`minEnclosingCircle`、`approxPolyDP` |
| 10 | `l10_histogram.py` | 直方图与均衡化 | `calcHist`、`equalizeHist`、CLAHE 局部均衡 |
| 11 | `l11_hough.py` | 霍夫变换 | `HoughLinesP` 直线检测、`HoughCircles` 圆检测 |
| 12 | `l12_template_match.py` | 模板匹配 | `matchTemplate`、`minMaxLoc`、匹配热力图 |
| 13 | `l13_video.py` | 视频读写 | `VideoWriter` 写视频、`VideoCapture` 逐帧读取与处理 |

建议按编号顺序学习：前面的课（读写、色彩、绘图）是后面课（阈值、轮廓、霍夫）的基础。

## 各课详细说明

### 第 01 课 — 图像读写与基本操作

**脚本：** `lessons/l01_image_io.py`

```bash
python -c "from lessons.l01_image_io import run; run()"
```

- 读取示例图 `scene.png`，查看宽高、通道数、数据类型。
- 用 `img[y, x]` 读取单个像素的 B/G/R 值（注意：行在前、列在后）。
- 用切片裁剪 ROI，并在原图上标出区域。
- 对比原图与灰度图。

**涉及 API：** `cv2.imread`、`img.shape`、`cv2.cvtColor(..., COLOR_BGR2GRAY)`

---

### 第 02 课 — 色彩空间

**脚本：** `lessons/l02_color_spaces.py`

```bash
python -c "from lessons.l02_color_spaces import run; run()"
```

- 理解 OpenCV 默认 **BGR** 与常见 **RGB** 的差异。
- 拆分 HSV 的 H / S / V 通道，观察各自含义。
- 用 `inRange` 在 HSV 空间提取红色区域（红色跨越 H 的 0 和 179 两端）。

**涉及 API：** `cv2.cvtColor`、`cv2.split`、`cv2.inRange`、`cv2.bitwise_and`

---

### 第 03 课 — 绘图

**脚本：** `lessons/l03_drawing.py`

```bash
python -c "from lessons.l03_drawing import run; run()"
```

- 在空白画布上画直线、箭头、矩形（空心 / 填充）、圆、椭圆、多边形。
- 对比 OpenCV 英文字体与 Pillow 中文标注。

**涉及 API：** `cv2.line`、`cv2.arrowedLine`、`cv2.rectangle`、`cv2.circle`、`cv2.ellipse`、`cv2.polylines`、`cv2.putText`

---

### 第 04 课 — 几何变换

**脚本：** `lessons/l04_transforms.py`

```bash
python -c "from lessons.l04_transforms import run; run()"
```

- 缩放时对比 `INTER_NEAREST` 与 `INTER_LINEAR` 的效果。
- 绕图像中心旋转 45°。
- 左右翻转，以及三点仿射变换。

**涉及 API：** `cv2.resize`、`cv2.getRotationMatrix2D`、`cv2.warpAffine`、`cv2.flip`、`cv2.getAffineTransform`

---

### 第 05 课 — 图像滤波

**脚本：** `lessons/l05_filtering.py`

```bash
python -c "from lessons.l05_filtering import run; run()"
```

- 人为添加椒盐噪声，对比不同滤波器的效果。
- 理解何时用中值滤波（去椒盐）、何时用双边滤波（保边平滑）。

**涉及 API：** `cv2.blur`、`cv2.GaussianBlur`、`cv2.medianBlur`、`cv2.bilateralFilter`、`cv2.filter2D`

---

### 第 06 课 — 阈值分割

**脚本：** `lessons/l06_thresholding.py`

```bash
python -c "from lessons.l06_thresholding import run; run()"
```

- 在几何图上对比固定阈值与 **Otsu** 自动阈值。
- 在光照不均的文档图上对比全局阈值与 **自适应阈值**。

**涉及 API：** `cv2.threshold`（含 `THRESH_OTSU`）、`cv2.adaptiveThreshold`

---

### 第 07 课 — 边缘检测

**脚本：** `lessons/l07_edges.py`

```bash
python -c "from lessons.l07_edges import run; run()"
```

- Sobel 水平 / 垂直梯度及合成结果。
- Laplacian 与 Canny 的对比。
- 不同 Canny 阈值参数对边缘多少的影响。

**涉及 API：** `cv2.Sobel`、`cv2.Laplacian`、`cv2.Canny`

---

### 第 08 课 — 形态学操作

**脚本：** `lessons/l08_morphology.py`

```bash
python -c "from lessons.l08_morphology import run; run()"
```

- 在二值图上观察腐蚀（变瘦）与膨胀（变胖）。
- 开运算去小白点，闭运算补缺口。
- 形态学梯度（类似描边）。

**涉及 API：** `cv2.erode`、`cv2.dilate`、`cv2.morphologyEx`、`cv2.getStructuringElement`

---

### 第 09 课 — 轮廓检测

**脚本：** `lessons/l09_contours.py`

```bash
python -c "from lessons.l09_contours import run; run()"
```

- 从二值图提取轮廓，打印每个轮廓的面积与顶点数。
- 绘制外接矩形、最小外接圆、多边形逼近。
- 理解 `RETR_TREE` 层级（圆环内外轮廓的父子关系）。

**涉及 API：** `cv2.findContours`、`cv2.drawContours`、`cv2.contourArea`、`cv2.arcLength`、`cv2.approxPolyDP`、`cv2.boundingRect`

---

### 第 10 课 — 直方图与均衡化

**脚本：** `lessons/l10_histogram.py`

```bash
python -c "from lessons.l10_histogram import run; run()"
```

- 绘制灰度直方图，理解"偏暗"在直方图上的形态。
- 对比全局 `equalizeHist` 与 **CLAHE** 局部均衡。

**涉及 API：** `cv2.calcHist`、`cv2.equalizeHist`、`cv2.createCLAHE`

---

### 第 11 课 — 霍夫直线与圆

**脚本：** `lessons/l11_hough.py`

```bash
python -c "from lessons.l11_hough import run; run()"
```

- 在 Canny 边缘上用 `HoughLinesP` 检测线段。
- 用 `HoughCircles` 检测太阳、球体等圆形目标。

**涉及 API：** `cv2.HoughLinesP`、`cv2.HoughCircles`

---

### 第 12 课 — 模板匹配

**脚本：** `lessons/l12_template_match.py`

```bash
python -c "from lessons.l12_template_match import run; run()"
```

- 从场景图中裁出窗户作为模板，在大图中滑动匹配。
- 用热力图可视化匹配分数，标出最佳位置。

**涉及 API：** `cv2.matchTemplate`、`cv2.minMaxLoc`、`cv2.applyColorMap`

---

### 第 13 课 — 视频读写

**脚本：** `lessons/l13_video.py`

```bash
python -c "from lessons.l13_video import run; run()"
```

- 用 `VideoWriter` 合成一段弹跳小球视频（不依赖摄像头）。
- 用 `VideoCapture` 逐帧读取，对每帧做 Canny 并写回新视频。
- 输出文件：`assets/bounce.mp4`、`output/bounce_canny.mp4`

**涉及 API：** `cv2.VideoWriter`、`cv2.VideoCapture`、`cv2.VideoWriter_fourcc`

---

## 示例素材

首次运行时会由 `lessons/demo_images.py` 自动生成，无需手动下载：

| 文件 | 用途 |
|------|------|
| `assets/scene.png` | 小风景图：色彩、滤波、边缘、霍夫圆、模板匹配 |
| `assets/shapes.png` | 几何图形：轮廓、形态学、阈值 |
| `assets/document.png` | 不均匀光照文档：自适应阈值、CLAHE |

## 辅助模块

| 文件 | 作用 |
|------|------|
| `lessons/common.py` | 中文标注（Pillow）、多图拼图 `show_panel`、自动保存到 `output/`、加载示例图 |
| `lessons/demo_images.py` | 程序化生成 `scene` / `shapes` / `document` 三张示例图 |

## 常见问题

**Q: 没有弹出窗口，只有 PNG 文件？**

A: 无图形界面环境（SSH、CI 等）下脚本会自动降级为只保存图片。结果在 `output/` 目录，用任意图片查看器打开即可。

**Q: 中文标注显示为方块？**

A: `common.py` 会依次尝试文泉驿微米黑、Noto Sans CJK 等系统字体。Linux 可安装：

```bash
sudo apt install fonts-wqy-microhei fonts-noto-cjk
```

**Q: 如何一次跑完所有课？**

A: 在项目根目录执行：

```bash
python - <<'PY'
from lessons import (
    l01_image_io, l02_color_spaces, l03_drawing, l04_transforms,
    l05_filtering, l06_thresholding, l07_edges, l08_morphology,
    l09_contours, l10_histogram, l11_hough, l12_template_match, l13_video,
)
for mod in (
    l01_image_io, l02_color_spaces, l03_drawing, l04_transforms,
    l05_filtering, l06_thresholding, l07_edges, l08_morphology,
    l09_contours, l10_histogram, l11_hough, l12_template_match, l13_video,
):
    mod.run()
PY
```

无图形界面时不会弹窗，结果仍会写入 `output/`。

**Q: 想用摄像头实时处理？**

A: 第 13 课末尾有提示。基本用法：

```python
import cv2
cap = cv2.VideoCapture(0)
while True:
    ok, frame = cap.read()
    if not ok:
        break
    cv2.imshow("camera", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release()
cv2.destroyAllWindows()
```

## 学习建议

1. **先跑再看代码**：每课先运行，对照 `output/` 里的拼图理解效果，再打开对应 `.py` 文件读实现。
2. **改参数实验**：例如 Canny 的双阈值、形态学核大小、霍夫的 `param2`，观察输出变化。
3. **串联知识**：第 06 课阈值 → 第 08 课形态学 → 第 09 课轮廓，是经典的分割流水线。

## 依赖

| 包 | 用途 |
|----|------|
| `opencv-python` | 核心图像 / 视频处理 |
| `numpy` | 数组与矩阵运算 |
| `Pillow` | 绘制中文标注（OpenCV 自带字体不支持中文） |

## 许可

本项目仅供学习使用，示例代码可自由修改和扩展。
