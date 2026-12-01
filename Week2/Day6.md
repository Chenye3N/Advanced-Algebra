1.对于线性方程组：

$$
\begin{cases}
a_{11}x_1+a_{12}x_2=b_1\\
a_{21}x_1+a_{22}x_2=b_2
\end{cases}
$$

当 $a_{11}a_{22}-a_{12}a_{21}\not=0$ 时，

$$
\begin{cases}
x_1=\dfrac{D_1}D\\\\
x_2=\dfrac{D_2}D
\end{cases}
$$
其中 $D=\begin{vmatrix}a_{11} & a_{12}\\a_{21} & a_{22}\end{vmatrix}$，$D_1=\begin{vmatrix}
b_1 & a_{12}\\
b_2 & a_{22}
\end{vmatrix}$，$D_2=\begin{vmatrix}
a_{11} & b_1\\
a_{21} & b_2
\end{vmatrix}$。

$n$ 元一次方程组：

$$
\sum\limits_{j=1}^n a_{i,j}x_j=b_i\ \ \ \ \ \ \ \ \ i=1,2,3,\dots,n
$$

2.定义：由 $1,2,3,\dots,n$ 这 $n$ 个自然数组成的有序数组称为一个 $n$ 级排列，$123\dots n$ 称为自然排列。

3.定义：在一个排列中，如果一对数前后位置与大小顺序相反，则称它们为一对逆序对。

排列 $j_1j_2j_3\dots j_n$ 的逆序对数记为 $\tau(j_1j_2j_3\dots j_n)$。

4.把一个排列中两个数位置互换得到另一个排列。这样一个变换称为一个对换。

- 对换改变排列的奇偶性。
- 奇偶排列各有 $\dfrac{n!}2$ 个。

5.$n$ 阶行列式

$$
A=
\begin{vmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{n1} & a_{n2} & \cdots & a_{nn}
\end{vmatrix}\\


D=\det(A)=\sum\limits_{j_1j_2\dots j_n}(-1)^{\tau(j_1j_2\dots j_n)}a_{1,j_1}a_{2,j_2}\dots a_{n,j_n}
$$