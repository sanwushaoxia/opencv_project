# 仿射变换为什么会让图像「变斜」？

本文配合 [第 04 课 `l04_transforms.py`](../lessons/l04_transforms.py) 阅读。该课用三对对应点把房屋 ROI 拉成斜四边形，本节从数学上解释**斜切（剪切 / shear）**从何而来。

---

## 1. 仿射变换是什么？

二维仿射变换把平面上的点 $(x, y)$ 映射到新点 $(x', y')$，形式为：

$$
\begin{bmatrix} x' \\ y' \end{bmatrix}
=
\begin{bmatrix} a & b \\ c & d \end{bmatrix}
\begin{bmatrix} x \\ y \end{bmatrix}
+
\begin{bmatrix} t_x \\ t_y \end{bmatrix}
$$

写成齐次坐标（OpenCV 用的 $2 \times 3$ 矩阵就是这种形式）：

$$
\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix}
=
\begin{bmatrix} a & b & t_x \\ c & d & t_y \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} x \\ y \\ 1 \end{bmatrix}
$$

OpenCV 中：

```python
M = cv2.getAffineTransform(src_pts, dst_pts)  # shape (2, 3)
warped = cv2.warpAffine(img, M, (w, h))
```

对应关系：

$$
M =
\begin{bmatrix}
a & b & t_x \\
c & d & t_y
\end{bmatrix}
$$

---

## 2. 仿射变换「允许」什么、「不允许」什么？

| 性质 | 仿射变换 |
|------|----------|
| 平行线仍平行 | ✅ 保持 |
| 共线点仍共线 | ✅ 保持 |
| 直线仍是直线 | ✅ 保持 |
| 线段长度 | ❌ 一般不保持 |
| 两直线夹角 | ❌ **一般不保持** |
| 垂直关系 | ❌ **一般不保持** |

**图像看起来「变斜」**，本质上就是：原来互相垂直的边（比如房屋的竖墙和横檐），变换后**不再垂直**；原来水平的边，变换后**不再水平**。

这种「角变了、矩形变平行四边形」的变形，数学上主要来自矩阵中的**剪切（shear）**分量，而不是单纯的旋转或缩放。

---

## 3. 旋转、缩放、剪切——三种基本变形的对比

### 3.1 纯旋转（不会变斜）

绕原点逆时针旋转角度 $\theta$：

$$
R(\theta) =
\begin{bmatrix}
\cos\theta & -\sin\theta \\
\sin\theta & \cos\theta
\end{bmatrix}
$$

- 所有角的大小不变，正方形仍是正方形。
- 第 04 课里的 `getRotationMatrix2D` 生成的就是这种（再附带平移把旋转中心挪到合适位置）。

### 3.2 纯缩放（不会变斜）

$$
S =
\begin{bmatrix}
s_x & 0 \\
0 & s_y
\end{bmatrix}
$$

- 矩形可以变长方形，但**角仍是 90°**。
- `cv2.resize` 的独立 $s_x, s_y$ 缩放属于这类。

### 3.3 剪切（变斜的直接原因）

**水平剪切**（$x$ 随 $y$ 偏移）：

$$
H_k =
\begin{bmatrix}
1 & k \\
0 & 1
\end{bmatrix},
\quad
\begin{bmatrix} x' \\ y' \end{bmatrix}
=
\begin{bmatrix} x + ky \\ y \end{bmatrix}
$$

**竖直剪切**（$y$ 随 $x$ 偏移）：

$$
V_k =
\begin{bmatrix}
1 & 0 \\
k & 1
\end{bmatrix},
\quad
\begin{bmatrix} x' \\ y' \end{bmatrix}
=
\begin{bmatrix} x \\ kx + y \end{bmatrix}
$$

当 $k \neq 0$ 时，单位正方形变成**平行四边形**，直角变斜角——这就是肉眼看到的「变斜」。

---

## 4. 一般仿射矩阵 = 旋转 + 缩放 + 剪切

任意 $2 \times 2$ 可逆矩阵 $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ 都可以分解为：

$$
A = R(\theta) \cdot S \cdot H_k
$$

（更严格地，还可做极分解 / SVD：$A = U \Sigma V^T$，其中 $U、V$ 是正交矩阵，$\Sigma$ 是对角缩放。）

**关键结论：**

> 只要 $A$ **不能**写成「正交矩阵 × 对角缩放」（即存在非零剪切），变换就会把直角拉成斜角。

判断一个变换是否含剪切，可以看 **SVD 的两个奇异值是否相等且 $U、V$ 是否只是旋转**；对初学者更直观的办法是：**看 preimage 里互相垂直的两个方向，image 里是否仍垂直**。

---

## 5. 为什么「三对点」会把房子拉斜？

OpenCV 的 `getAffineTransform` 需要 **3 对非共线点**，因为仿射矩阵有 **6 个自由度**（$a,b,c,d,t_x,t_y$），每个点提供 2 个方程：

$$
\begin{cases}
x'_i = a x_i + b y_i + t_x \\
y'_i = c x_i + d y_i + t_y
\end{cases}
\quad (i = 1,2,3)
$$

共 6 个方程，恰好解 6 个未知数。

### 第 04 课中的具体数据

源三角形（房屋 ROI 的三个角，原图中是**直角三角形**）：

$$
A=(78,168),\quad B=(248,168),\quad C=(78,388)
$$

- $\overrightarrow{AB} = (170, 0)$：水平  
- $\overrightarrow{AC} = (0, 220)$：竖直  
- $\overrightarrow{AB} \perp \overrightarrow{AC}$

目标三角形（人为指定的三个新位置）：

$$
A'=(40,120),\quad B'=(300,80),\quad C'=(90,420)
$$

- $\overrightarrow{A'B'} = (260, -40)$  
- $\overrightarrow{A'C'} = (50, 300)$

**验证夹角是否仍为 90°：**

$$
\overrightarrow{A'B'} \cdot \overrightarrow{A'C'}
= 260 \times 50 + (-40) \times 300
= 13000 - 12000
= 1000 \neq 0
$$

点积不为零 → **两向量不再垂直** → 唯一满足三对点对应关系的仿射变换**必然包含剪切** → 房子看起来被「拉斜」了。

直观图：

```
原图（直角）              变换后（斜角）
    B ——— A                   B'
    |                       ╱
    |                      ╱
    C                     A' ——— C'
   横平竖直                  边不再垂直
```

---

## 6. 从代数上看：水平边如何变斜

原图中 $A、B$ 的 $y$ 坐标相同（$y=168$），所以边 $AB$ 水平。

变换后：

$$
\begin{aligned}
y'_{A} &= c \cdot 78 + d \cdot 168 + t_y = 120 \\
y'_{B} &= c \cdot 248 + d \cdot 168 + t_y = 80
\end{aligned}
$$

两式相减：

$$
y'_{B} - y'_{A} = c \cdot (248 - 78) = 170c = 80 - 120 = -40
\quad\Rightarrow\quad
c = -\frac{4}{17}
$$

只要 $c \neq 0$，**$x$ 不同的两点，$y'$ 就不再相同**——原来水平的边，变换后必有坡度：

$$
\frac{\Delta y'}{\Delta x'} \neq 0
$$

同理，原图中竖边 $AC$（$x=78$ 恒定）变换后 $x'$ 随点变化，竖直关系也被破坏。

这正是剪切矩阵中「$x$ 和 $y$ 耦合」的体现：$x' = ax + by + t_x$ 里 $b \neq 0$，或 $y' = cx + dy + t_y$ 里 $c \neq 0$。

---

## 7. 怎样变换才「不会变斜」？

下列情况**不会出现剪切**，图像只会旋转、翻转、缩放（形状相似）：

1. **纯旋转** + 平移  
2. **均匀缩放** $s_x = s_y$ + 旋转 + 平移  
3. 源三角形与目标三角形**相似**（角相等、边成比例），且方向一致  

下列情况**一定会变斜**（或至少变角）：

1. 三对点指定的三角形**角度变了**（如第 04 课）  
2. $s_x \neq s_y$ 的非均匀缩放再叠加旋转（矩形变菱形，角会变）  
3. 显式剪切矩阵 $H_k$、$V_k$  

---

## 8. 与透视变换的对比（扩展）

| | 仿射 Affine | 透视 Perspective |
|---|-------------|------------------|
| 矩阵大小 | $2 \times 3$ | $3 \times 3$ |
| 自由度 | 6 | 8 |
| 平行线 | 保持平行 | **不**保持 |
| 典型效果 | 拉斜、错切 | 近大远小、梯形 |

仿射已经能「变斜」，但**不能把平行线拉成相交线**；若要模拟相机俯仰造成的梯形，需要 `getPerspectiveTransform`（4 对点）。

---

## 9. 动手验证（建议）

在项目根目录运行第 04 课：

```bash
conda activate py38
python -c "from lessons.l04_transforms import run; run()"
```

观察 `output/04_几何变换.png` 中「三点仿射（房子被拉斜）」一帧，并对照代码：

```python
src = np.float32([[78, 168], [248, 168], [78, 388]])
dst = np.float32([[40, 120], [300, 80], [90, 420]])
M = cv2.getAffineTransform(src, dst)
```

可尝试修改 `dst`，使 $A'B'$ 水平（$y'_{A} = y'_{B}$）且 $A'C'$ 竖直（$x'_{A} = x'_{C}$），再跑一遍——若三边仍构成与原图相似的直角三角形，变斜感会明显减弱。

---

## 10. 小结

1. **仿射变换**是线性部分 $A$ 加平移 $t$；OpenCV 用 $2 \times 3$ 矩阵表示。  
2. **变斜**是因为 $A$ 中含有**剪切分量**，使原本垂直的方向不再垂直。  
3. **三对点**决定 6 个参数；若目标三角形与原三角形**角不同**，解出的变换必然含剪切——第 04 课正是如此。  
4. **纯旋转 / 均匀缩放**不会变斜；**非均匀缩放 + 旋转**或**指定三对「歪」的点**才会。  
5. 公式 $\overrightarrow{A'B'} \cdot \overrightarrow{A'C'} \neq 0$ 是判断「是否被拉斜」的一个快速代数检验。

---

## 参考资料

- OpenCV 文档：[Affine Transformations](https://docs.opencv.org/4.x/d4/d61/tutorial_warp_affine.html)
- 本项目代码：[`lessons/l04_transforms.py`](../lessons/l04_transforms.py)
