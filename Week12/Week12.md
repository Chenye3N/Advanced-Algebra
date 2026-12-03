# 2026版第十二周作业（矩阵的特征值与特征向量（一））

## A组作业（必做）

**1.** 设

$$
A=\begin{bmatrix}
2&1&1&\cdots&1\\
1&2&1&\cdots&1\\
1&1&2&\cdots&1\\
\vdots&\vdots&\vdots&&\vdots\\
1&1&1&\cdots&2
\end{bmatrix},
$$

求 $A$ 的特征值与特征向量.

>$D_n=|A-\lambda I|=\begin{vmatrix}2-\lambda&1&1&\cdots&1\\1&2-\lambda&1&\cdots&1\\1&1&2-\lambda&\cdots&1\\\vdots&\vdots&\vdots&&\vdots\\1&1&1&\cdots&2-\lambda\end{vmatrix}=\begin{vmatrix}2-\lambda&1&1&\cdots&1\\\lambda-1&1-\lambda&0&\cdots&0\\0&\lambda-1&1-\lambda&\cdots&0\\\vdots&\vdots&\vdots&&\vdots\\0&0&0&\cdots&1-\lambda\end{vmatrix}$.
>
>$D_n=(1-\lambda)D_{n-1}+(1-\lambda)^{n-1}$
>
>因此 $\lambda=1$ 或 $\lambda=n+1$.
>
>当 $\lambda=1$ 时，$x_1+x_2+\cdots+x_n=0$，因此 $x_1=-x_2-\cdots-x_n$，所以 $\alpha_1=\begin{bmatrix}-1\\1\\0\\\vdots\\0\end{bmatrix},\alpha_2=\begin{bmatrix}-1\\0\\1\\\vdots\\0\end{bmatrix},\cdots,\alpha_{n-1}=\begin{bmatrix}-1\\0\\0\\\vdots\\1\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda=1$ 的线性无关的特征向量.
>
>当 $\lambda=n+1$ 时，$x_1=x_2=\cdots=x_n$，因此 $\alpha_n=\begin{bmatrix}1\\1\\\vdots\\1\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda=n+1$ 的特征向量.

**2.** 设 $n$ 维非零向量

$$
\alpha=\begin{bmatrix}a_1\\a_2\\\vdots\\a_n\end{bmatrix},\quad
\beta=\begin{bmatrix}b_1\\b_2\\\vdots\\b_n\end{bmatrix},
$$

并且 $\alpha^{T}\beta=0$. 令矩阵 $A=\alpha\beta^{T}$，求 $A$ 的所有特征值与特征向量以及 $A^{2}$.

>$|A-\lambda I|=(-\lambda)^n|I-\frac{1}{\lambda}\alpha\beta^{T}|=(-\lambda)^n|1-\frac{1}{\lambda}\beta^T\alpha|=(-\lambda)^n|1-0|=(-\lambda)^n$.
>
>因此，$A$ 的特征值为 $\lambda=0$，其代数重数为 $n$.
>
>当 $\lambda=0$ 时，$A\alpha=\alpha\beta^{T}\alpha=\alpha(\alpha^{T}\beta)=0$，因此 $\alpha$ 是 $A$ 从属于特征值 $\lambda=0$ 的特征向量。
>
>当 $\lambda=0$ 时，$A\beta=\alpha\beta^{T}\beta=\beta(\alpha^{T}\beta)=0$，因此 $\beta$ 是 $A$ 从属于特征值 $\lambda=0$ 的特征向量。
>
>$A^2=\alpha\beta^{T}\alpha\beta^{T}=\alpha(\beta^{T}\alpha)\beta^{T}=\alpha\cdot0\cdot\beta^{T}=O$.

**3.** 设 $A$ 是实反对称矩阵，证明：

(1) 将 $A$ 看作复矩阵，$A$ 的特征值为 $\pm bi,\ b\in\mathbb{R}$；

>

(2) $|I_n-3A^{2}|>0$.

**4.** 设 $2$ 阶实矩阵 $A$ 和 $B$ 满足 $B=2A$，并且矩阵 $A$ 的特征值为 $-\dfrac{1}{2},2$，若

$$
M=\begin{bmatrix}B&A\\A&B\end{bmatrix},
$$

求 $\det(M)$.

**5.** 设 $n\ge3$，$A$ 为 $n$ 阶实对称矩阵，

$$
v=\begin{bmatrix}a_1\\a_2\\\vdots\\a_n\end{bmatrix},\quad
\omega=\begin{bmatrix}b_1\\b_2\\\vdots\\b_n\end{bmatrix}
$$

分别是矩阵 $A$ 从属于特征值 $\mu_1,\mu_2$ 的实特征向量，$\mu_1\neq\mu_2$，令

$$
B=\begin{bmatrix}
a_1+b_1&a_1+b_2&\cdots&a_1+b_n\\
a_2+b_1&a_2+b_2&\cdots&a_2+b_n\\
\vdots&\vdots&&\vdots\\
a_n+b_1&a_n+b_2&\cdots&a_n+b_n
\end{bmatrix},
$$

求 $B$ 的所有特征值.

**6.** 设 $A$ 是 $3$ 阶正交矩阵，且 $|A|=1$.

(1) 证明：$1$ 是 $A$ 的特征值.

(2) 证明：$A$ 的特征多项式可表示为 $f(\lambda)=\lambda^{3}-a\lambda^{2}+a\lambda-1\ (a\in\mathbb{R})$.

(3) 如果 $A$ 的特征值全为实数，且 $|A+I_3|\neq0$，证明：$A^{T}=A^{2}-3A+3I_3$.

**7.** $k$ 取何值时，矩阵

$$
A=\begin{bmatrix}
7&2&-2\\
-k&3&k\\
4&2&1
\end{bmatrix}
$$

可以对角化？在 $A$ 可以对角化时，求可逆矩阵 $P$，使 $P^{-1}AP$ 成为对角阵.

**8.** 设

$$
A=\begin{bmatrix}
1&-1\\
2&0\\
-3&-1\\
0&2
\end{bmatrix},\quad
B=\begin{bmatrix}
2&0&2&1\\
1&2&1&3
\end{bmatrix},
$$

问 $AB$ 是否可以对角化？并说明理由.

**9.** 已知矩阵

$$
A=\begin{bmatrix}
3&0&0\\
0&1&1\\
0&1&x
\end{bmatrix}
$$

与矩阵 $B=\operatorname{diag}(2,y,3)$ 相似，

(1) 求 $x$ 与 $y$；

(2) 求一可逆矩阵 $P$，使得 $P^{-1}AP=B$.

**10.** 已知矩阵

$$
A=\begin{bmatrix}
5&-2&3\\
1&2&3\\
-1&a&1
\end{bmatrix}
$$

的特征方程有一个二重根，求 $a$ 的值，并讨论 $A$ 是否可以对角化.

**11.** 求正交阵 $Q$，使得 $Q^{T}AQ$ 为对角阵.

(1) $A=\begin{bmatrix}2&1&0\\1&3&1\\0&1&2\end{bmatrix}$；

(2) $A=\begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix}$.

**12.** 设 $3$ 阶实对称矩阵 $A$ 的秩为 $2$，$\lambda_1=\lambda_2=4$，并且 $\alpha_1=(1,1,0)^{T},\alpha_2=(2,1,1)^{T},\alpha_3=(-1,-2,1)^{T}$ 都是 $A$ 从属于特征值 $\lambda_2=4$ 的特征向量，求矩阵 $A$.

**13.** 设 $A,B$ 为实对称矩阵，并且 $A$ 和 $B$ 具有相同的特征多项式，证明：$A\sim B$.

**14.** 设 $A=(a_{ij})_{n\times n}$ 是一个上三角阵，证明：

(1) 若 $a_{11},a_{22},\cdots,a_{nn}$ 互异，则 $A$ 可以对角化.

(2) 若 $a_{11}=a_{22}=\cdots=a_{nn}$，并且至少有一个 $a_{kl}\neq0\ (l>k)$，则 $A$ 不可以对角化.

**15.** 设 $A$ 为 $n$ 阶矩阵，$\alpha_1,\alpha_2,\cdots,\alpha_n$ 为 $n$ 维非零列向量，

$$
A\alpha_j=\alpha_{j+1},\quad j=1,2,\cdots,n-1,\qquad A\alpha_n=0.
$$

证明：

(1) 向量组 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关.

(2) $A$ 不可以对角化.