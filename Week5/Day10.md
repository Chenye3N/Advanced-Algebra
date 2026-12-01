1. 矩阵（$A,B,C$）——$m\times n$ 矩形数表

$A=\begin{pmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn}
\end{pmatrix},a_{ij}\in\mathbb{K}$。

2. 初等行（列）变换

$r_i\longleftrightarrow r_j$：交换第 $i$ 行和第 $j$ 行。

$c_i\longleftrightarrow c_j$：交换第 $i$ 列和第 $j$ 列。

$kr_i$：将第 $i$ 行的每个元素乘以非零数 $k$。

$kc_i$：将第 $i$ 列的每个元素乘以非零数 $k$。

$r_i\longrightarrow r_i+\lambda r_j$：将第 $j$ 行的 $\lambda$ 倍加到第 $i$ 行。

$c_i\longrightarrow c_i+\lambda c_j$：将第 $j$ 列的 $\lambda$ 倍加到第 $i$ 列。

3. （简化行）阶梯形矩阵

(1). 零行一定在非零行的下侧。

(2). 下一个非零行的首非零元一定在上一行的首非零元的右侧。

4. 任给 $m\times n$ 矩阵 $A$，经过有限次初等行变换（列变换）可以将其化为阶梯形矩阵（消元法）。

5. 增广矩阵

$[A|\overrightarrow\beta]$：由系数矩阵 $A$ 和常数向量 $\overrightarrow\beta$ 组成的矩阵。