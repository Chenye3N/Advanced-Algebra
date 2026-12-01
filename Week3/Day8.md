1. $\delta_{ij}=\begin{cases} 1,i=j\\0,i\not=j\end{cases}$。

2. 行、相列和等。

$D=\begin{vmatrix}a&b&\cdots&b\\b&a&\cdots&b\\\vdots&\vdots&\ddots&\cdots\\b&b&\cdots&a\end{vmatrix}=(a+(n-1)b)\begin{vmatrix}1&1&\cdots&1\\b&a&\cdots&b\\\vdots&\vdots&\ddots&\cdots\\b&b&\cdots&a\end{vmatrix}=(a-b)^{n-1}$

3. 箭形行列式

$D=\begin{vmatrix}x+1&x&\cdots&x\\x&x+2&\cdots&x\\\vdots&\vdots&\ddots&\cdots\\x&x&\cdots&a\end{vmatrix}\xrightarrow{r_j-r_1}\begin{vmatrix}x+1&x&\cdots&x\\-1&2&\cdots&0\\\vdots&\vdots&\ddots&\cdots\\-1&0&\cdots&n\end{vmatrix}\xrightarrow{c_i+\frac 1jc_j}\begin{vmatrix}x+1+\sum\limits_{j=1}^n\frac xj&x&\cdots&x\\0&2&\cdots&0\\\vdots&\vdots&\ddots&\cdots\\0&0&\cdots&n\end{vmatrix}$

4. Vandermonde 行列式

$V_n=\begin{vmatrix}1&1&\cdots&1\\x_1&x_2&\cdots&x_n\\x_1^2&x_2^2&\cdots&x_n^2\\\vdots&\vdots&&\vdots\\x_1^{n-1}&x_2^{n-1}&\cdots&x_n^{n-1}\end{vmatrix}=\prod\limits_{1\le i<j\le n}(x_j-x_i)$

5. 三对角行列式

    三对角行列式是指**非零元素只出现在主对角线、主对角线上下两条次对角线上的行列式**。它的一般形式是：

$$
D_n=
\begin{vmatrix}
b_1 & c_1 & 0 & \cdots & 0\\
a_2 & b_2 & c_2 & \cdots & 0\\
0 & a_3 & b_3 & \cdots & 0\\
\vdots & \vdots & \vdots & \ddots & \vdots\\
0 & 0 & 0 & \cdots & b_n
\end{vmatrix}
$$

其中：

- $a_i$：下对角线元素
- $b_i$：主对角线元素
- $c_i$：上对角线元素

设 $D_n$ 为 $n$ 阶三对角行列式。按第一行展开，可以得到递推公式：

$$
D_n=b_1D_{n-1}-a_2c_1D_{n-2}
$$

