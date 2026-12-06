# 2026版第十二周作业（矩阵的特征值与特征向量（一））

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

>设 $\lambda$ 为 $A$ 的特征值，$\alpha$ 为 $A$ 从属于 $\lambda$ 的特征向量，则有
>$$
>A\alpha=\lambda\alpha.
>$$
>两边取共轭转置，得到
>$$
>\alpha^{T}A^{T}=\bar\lambda\alpha^{T}.
>$$
>
>由于 $A$ 是实反对称矩阵，因此 $A^{T}=-A$，因此有
>$$
>\alpha^{T}(-A)=\bar\lambda\alpha^{T}.
>$$
>两边同时乘以 $-1$，得到
>$$
>\alpha^{T}A=-\bar\lambda\alpha^{T}.
>$$
>
>右乘 $\alpha$，得到
>$$
>\alpha^{T}A\alpha=-\bar\lambda\alpha^{T}\alpha.
>$$
>由于 $A\alpha=\lambda\alpha$，因此有
>$$
>(\lambda+\bar\lambda)\alpha^{T}\alpha=0
>$$
>由于 $\alpha$ 是非零向量，因此 $\alpha^{T}\alpha\neq0$，因此有 $\lambda+\bar\lambda=0$，即 $\lambda$ 为纯虚数，设 $\lambda=bi$，其中 $b\in\mathbb{R}$.
>
>又因为 $A$ 是实矩阵，因此特征值按共轭成对出现，因此 $\pm bi$ 也是 $A$ 的特征值.

(2) $|I_n-3A^{2}|>0$.

>由于 $A$ 是实反对称矩阵，因此 $A$ 的特征值为 $\pm bi,\ b\in\mathbb{R}$，因此 $A^{2}$ 的特征值为 $-b^2$，其中 $b\in\mathbb{R}$.
>
>因此 $I_n-3A^{2}$ 的特征值为 $1+3b^2>0$.
>
>因此 $|I_n-3A^2|=\prod\lambda>0$.

**4.** 设 $2$ 阶实矩阵 $A$ 和 $B$ 满足 $B=2A$，并且矩阵 $A$ 的特征值为 $-\dfrac{1}{2},2$，若

$$
M=\begin{bmatrix}B&A\\A&B\end{bmatrix},
$$

求 $\det(M)$.

>$\det(M)=\det(B-A)\det(B+A)=\det(A)\det(3A)=3^2\det(A)^2=9\cdot(-\frac{1}{2}\cdot2)^2=9$.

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

>$\begin{aligned}|B-\lambda I|&=\begin{vmatrix}a_1+b_1-\lambda&a_1+b_2&\cdots&a_1+b_n\\a_2+b_1&a_2+b_2-\lambda&\cdots&a_2+b_n\\\vdots&\vdots&&\vdots\\a_n+b_1&a_n+b_2&\cdots&a_n+b_n-\lambda\end{vmatrix}\\&=(\lambda)^{n-2}(\lambda^2-\lambda(\sum\limits_{i=1}^n(a_i+b_i))+(\sum\limits_{i=1}^na_i)(\sum\limits_{j=1}^nb_j)-n\sum\limits_{i=1}^na_i b_i)\end{aligned}$.
>
>解得 $\lambda=0$。

**6.** 设 $A$ 是 $3$ 阶正交矩阵，且 $|A|=1$.

(1) 证明：$1$ 是 $A$ 的特征值.

>由于 $A$ 是正交矩阵，因此 $AA^T=I_3$，因此 $|A|^2=|AA^T|=|I_3|=1$，所以 $|A|=\pm1$，又因为 $|A|=1$，而 $|A|=\lambda_1\lambda_2\lambda_3$，其中 $\lambda_1,\lambda_2,\lambda_3$ 是 $A$ 的特征值，因此 $\lambda_1\lambda_2\lambda_3=1$，所以 $1$ 是 $A$ 的特征值.

(2) 证明：$A$ 的特征多项式可表示为 $f(\lambda)=\lambda^{3}-a\lambda^{2}+a\lambda-1\ (a\in\mathbb{R})$.

>由于 $A$ 是 $3$ 阶矩阵，因此 $f(\lambda)=\lambda^{3}-a\lambda^{2}+b\lambda-c\ (a,b,c\in\mathbb{R})$，又因为 $|A|=1$，所以 $c=1$，因此 $f(\lambda)=\lambda^{3}-a\lambda^{2}+b\lambda-1$，又因为 $1$ 是 $A$ 的特征值，所以 $f(1)=0$，因此 $1-a+b-1=0$，所以 $b=a$，因此 $f(\lambda)=\lambda^{3}-a\lambda^{2}+a\lambda-1$.

(3) 如果 $A$ 的特征值全为实数，且 $|A+I_3|\neq0$，证明：$A^{T}=A^{2}-3A+3I_3$.

>由于 $A$ 是正交矩阵，因此 $A^T=A^{-1}$。又因为 $A$ 的特征值全为实数，所以 $A$ 可以对角化。设 $P$ 是可逆矩阵，使得 $P^{-1}AP=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)$，其中 $\lambda_1,\lambda_2,\lambda_3$ 是 $A$ 的特征值。则有
>$$
>A^{T}=(P^{-1}AP)^{T}=P^{T}\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)P^{-T}
>$$
>又因为 $|A+I_3|\neq0$，所以 $\lambda_i+1\neq0$，因此 $\frac{1}{\lambda_i+1}$ 存在。于是有
>$$
>A^{T}=P^{T}\operatorname{diag}\left(\frac{1}{\lambda_1+1},\frac{1}{\lambda_2+1},\frac{1}{\lambda_3+1}\right)P^{-T}
>$$
>而
>$$
>A^{2}-3A+3I_3=P^{T}\operatorname{diag}(\lambda_1^2-3\lambda_1+3,\lambda_2^2-3\lambda_2+3,\lambda_3^2-3\lambda_3+3)P^{-T}
>$$
>由于 $\lambda_i^2-3\lambda_i+3=(\lambda_i-1)^2+2>0$，所以有
>$$
>A^{T}=A^{2}-3A+3I_3.
>$$

**7.** $k$ 取何值时，矩阵

$$
A=\begin{bmatrix}
7&2&-2\\
-k&3&k\\
4&2&1
\end{bmatrix}
$$

可以对角化？在 $A$ 可以对角化时，求可逆矩阵 $P$，使 $P^{-1}AP$ 成为对角阵.

>$|A-\lambda I|=\begin{vmatrix}7-\lambda&2&-2\\-k&3-\lambda&k\\4&2&1-\lambda\end{vmatrix}=-(\lambda-3)^2(\lambda-5)$.
>
>$\lambda_1=3$，代数重数为 $2$，$\lambda_2=5$，代数重数为 $1$.
>
>$\lambda=3$ 时，解方程组 $(A-3I)x=0$，得到 $\alpha_1=\begin{bmatrix}\frac{\sqrt3}3\\\frac{\sqrt3}3\\\frac{\sqrt3}3\end{bmatrix},\alpha_2=\begin{bmatrix}\frac{\sqrt5}5\\0\\\frac{2\sqrt5}5\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_1=3$ 的线性无关的特征向量.
>
>$\lambda=5$ 时，解方程组 $(A-5I)x=0$，得到 $\alpha_3=\begin{bmatrix}-\frac{\sqrt2}2\\\frac{\sqrt2}2\\0\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_2=5$ 的特征向量.
>
>$P=\begin{bmatrix}\alpha_1&\alpha_2&\alpha_3\end{bmatrix}=\begin{bmatrix}\frac{\sqrt3}3&\frac{\sqrt5}5&-\frac{\sqrt2}2\\\frac{\sqrt3}3&0&\frac{\sqrt2}2\\\frac{\sqrt3}3&\frac{2\sqrt5}5&0\end{bmatrix}$，则 $P^{-1}AP=\operatorname{diag}(3,3,5)$.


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

>$|\lambda I_4-AB|=|\lambda I_2-BA|=\begin{vmatrix}\lambda+4&2\\-2&\lambda-4\end{vmatrix}=(\lambda+4)(\lambda-4)+4=\lambda^2-12$.
>
>则 $AB$ 的特征值为 $\lambda_1=2\sqrt3$，$\lambda_2=-2\sqrt3$，$\lambda_3=\lambda_4=0$.
>
>对于 $\lambda=0$，其代数重数为 $2$，$r(AB)=r(A)=2$，因此 $\lambda=0$ 的几何重数为 $2$.
>
>因此 $AB$ 每个特征值的几何重数等于其代数重数，所以 $AB$ 可以对角化.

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

>$|A-\lambda I|=\begin{vmatrix}3-\lambda&0&0\\0&1-\lambda&1\\0&1&x-\lambda\end{vmatrix}=(3-\lambda)((1-\lambda)(x-\lambda)-1)=(3-\lambda)(\lambda^2-(x+1)\lambda+x-1)$
>
>由于 $A\sim B$，所以 $|A-\lambda I|=|B-\lambda I|$，因此有
>$$
>(3-\lambda)(\lambda^2-(x+1)\lambda+x-1)=(2-\lambda)(y-\lambda)(3-\lambda)
>$$
>比较系数，得到 $x=2$，$y=1$.

(2) 求一可逆矩阵 $P$，使得 $P^{-1}AP=B$.

>当 $\lambda=2$ 时，解方程组 $(A-2I)x=0$，得到 $\alpha_1=\begin{bmatrix}0\\\frac{\sqrt2}2\\\frac{\sqrt2}2\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_1=2$ 的特征向量.
>
>当 $\lambda=1$ 时，解方程组 $(A-I)x=0$，得到 $\alpha_2=\begin{bmatrix}0\\-\frac{\sqrt2}2\\\frac{\sqrt2}2\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_2=1$ 的特征向量.
>当 $\lambda=3$ 时，解方程组 $(A-3I)x=0$，得到 $\alpha_3=\begin{bmatrix}1\\0\\0\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_3=3$ 的特征向量.
>
>$P=\begin{bmatrix}\alpha_1&\alpha_2&\alpha_3\end{bmatrix}=\begin{bmatrix}0&0&1\\\frac{\sqrt2}2&-\frac{\sqrt2}2&0\\\frac{\sqrt2}2&\frac{\sqrt2}2&0\end{bmatrix}$，则 $P^{-1}AP=B$.

**10.** 已知矩阵

$$
A=\begin{bmatrix}
5&-2&3\\
1&2&3\\
-1&a&1
\end{bmatrix}
$$

的特征方程有一个二重根，求 $a$ 的值，并讨论 $A$ 是否可以对角化.

>$|A-\lambda I|=\begin{vmatrix}5-\lambda&-2&3\\1&2-\lambda&3\\-1&a&1-\lambda\end{vmatrix}=-\lambda^3+8\lambda^2+(3a-22)\lambda-12a+24$.
>
>设 $f(\lambda)=-\lambda^3+8\lambda^2+(3a-22)\lambda-12a+24=-(\lambda-\lambda_1)(\lambda-\lambda_2)^2$，其中 $\lambda_1\neq\lambda_2$，则有
>$$
>\begin{cases}
>\lambda_1+2\lambda_2=8\\
>\lambda_1\lambda_2+\lambda_2^2=3a-22\\
>\lambda_1\lambda_2^2=12a-24
>\end{cases}
>$$
>解得 $a=2$，$\lambda_1=6$，$\lambda_2=1$.
>
>对于 $\lambda_1=6$，$r(A-6I)=2$，因此 $\lambda_1=6$ 的几何重数为 $1$.
>
>对于 $\lambda_2=1$，$r(A-I)=1$，因此 $\lambda_2=1$ 的几何重数为 $2$。
>
>由于每个特征值的几何重数等于其代数重数，所以 $A$ 可以对角化.

**11.** 求正交阵 $Q$，使得 $Q^{T}AQ$ 为对角阵.

(1) $A=\begin{bmatrix}2&1&0\\1&3&1\\0&1&2\end{bmatrix}$；

>$f(\lambda)=|A-\lambda I|=\begin{vmatrix}2-\lambda&1&0\\1&3-\lambda&1\\0&1&2-\lambda\end{vmatrix}=-\lambda^3+7\lambda^2-14\lambda+8=-(\lambda-1)(\lambda-2)(\lambda-4)$.
>
>对于 $\lambda=1$，解方程组 $(A-I)x=0$，得到 $\alpha_1=\begin{bmatrix}-\frac{\sqrt3}3\\\frac{\sqrt3}3\\-\frac{\sqrt3}3\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_1=1$ 的特征向量.
>
>对于 $\lambda=2$，解方程组 $(A-2I)x=0$，得到 $\alpha_2=\begin{bmatrix}-\frac{\sqrt6}6\\\frac{\sqrt6}3\\\frac{\sqrt6}6\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_2=2$ 的特征向量.
>
>对于 $\lambda=4$，解方程组 $(A-4I)x=0$，得到 $\alpha_3=\begin{bmatrix}\frac{\sqrt2}2\\0\\-\frac{\sqrt2}2\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_3=4$ 的特征向量.
>
>$Q=\begin{bmatrix}\alpha_1&\alpha_2&\alpha_3\end{bmatrix}=\begin{bmatrix}-\frac{\sqrt3}3&-\frac{\sqrt6}6&\frac{\sqrt2}2\\\frac{\sqrt3}3&\frac{\sqrt6}3&0\\-\frac{\sqrt3}3&\frac{\sqrt6}6&-\frac{\sqrt2}2\end{bmatrix}$.

(2) $A=\begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix}$.

>$f(\lambda)=|A-\lambda I|=\begin{vmatrix}2-\lambda&1&1\\1&2-\lambda&1\\1&1&2-\lambda\end{vmatrix}=-\lambda^3+6\lambda^2-9\lambda+4=-(\lambda-1)^2(\lambda-4)$.
>
>当 $\lambda=1$ 时，解方程组 $(A-I)x=0$，得到 $\alpha_1=\begin{bmatrix}-\frac{\sqrt2}2\\\frac{\sqrt2}2\\0\end{bmatrix},\alpha_2=\begin{bmatrix}-\frac{\sqrt6}6\\-\frac{\sqrt6}6\\\frac{\sqrt6}3\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_1=1$ 的线性无关的特征向量.
>
>当 $\lambda=4$ 时，解方程组 $(A-4I)x=0$，得到 $\alpha_3=\begin{bmatrix}\frac{\sqrt3}3\\\frac{\sqrt3}3\\\frac{\sqrt3}3\end{bmatrix}$ 是 $A$ 从属于特征值 $\lambda_2=4$ 的特征向量.
>
>$Q=\begin{bmatrix}\alpha_1&\alpha_2&\alpha_3\end{bmatrix}=\begin{bmatrix}-\frac{\sqrt2}2&-\frac{\sqrt6}6&\frac{\sqrt3}3\\\frac{\sqrt2}2&-\frac{\sqrt6}6&\frac{\sqrt3}3\\0&\frac{\sqrt6}3&\frac{\sqrt3}3\end{bmatrix}$.

**12.** 设 $3$ 阶实对称矩阵 $A$ 的秩为 $2$，$\lambda_1=\lambda_2=4$，并且 $\alpha_1=(1,1,0)^{T},\alpha_2=(2,1,1)^{T},\alpha_3=(-1,-2,1)^{T}$ 都是 $A$ 从属于特征值 $\lambda_2=4$ 的特征向量，求矩阵 $A$.

>$B=\operatorname{diag}(0,4,4)\sim A$.
>
>由于任意不同特征值对应的特征向量相互正交，因此
>
>$$\begin{cases}\alpha_1^T\alpha_3=0\\ \alpha_2^T\alpha_3=0\end{cases}$$
>
>取 $\alpha_3=(1,-1,-1)^T$.
>
>$P=\begin{bmatrix}\frac{1}{\sqrt3}\alpha_3&\frac{1}{\sqrt2}\alpha_1&\frac{1}{\sqrt6}\alpha_2\end{bmatrix}=\begin{bmatrix}\frac{1}{\sqrt3}&\frac{1}{\sqrt2}&\frac{1}{\sqrt6}\\\frac{-1}{\sqrt3}&\frac{1}{\sqrt2}&\frac{-1}{\sqrt6}\\\frac{-1}{\sqrt3}&0&\frac{1}{\sqrt6}\end{bmatrix}$，则 $P^{-1}AP=B$.
>
>因此 $A=PBP^{-1}=PBP^T$.
>
>则 $A=\begin{bmatrix}\frac{8}{3}&\frac{4}{3}&\frac{4}{3}\\\frac{4}{3}&\frac{8}{3}&-\frac{4}{3}\\\frac{4}{3}&-\frac{4}{3}&\frac{8}{3}\end{bmatrix}$.

**13.** 设 $A,B$ 为实对称矩阵，并且 $A$ 和 $B$ 具有相同的特征多项式，证明：$A\sim B$.

>由于 $A,B$ 为实对称矩阵，则必存在正交矩阵 $P,Q$，使得 $P^{-1}AP=\operatorname{diag}(\lambda_1,\lambda_2,\cdots,\lambda_n)$，$Q^{-1}BQ=\operatorname{diag}(\lambda_1,\lambda_2,\cdots,\lambda_n)$，其中 $\lambda_1,\lambda_2,\cdots,\lambda_n$ 是 $A,B$ 的特征值。
>
>则 $A\sim\operatorname{diag}(\lambda_1,\lambda_2,\cdots,\lambda_n)\sim B$.
>
>因此 $A\sim B$.

**14.** 设 $A=(a_{ij})_{n\times n}$ 是一个上三角阵，证明：

(1) 若 $a_{11},a_{22},\cdots,a_{nn}$ 互异，则 $A$ 可以对角化.

>上三角矩阵的特征值即其主对角线上的元素。
>
>若 $a_{11},a_{22},\cdots,a_{nn}$ 互异，则每个特征值的代数重数为 $1$，因此每个特征值的几何重数也为 $1$。
>
>则 $A$ 可以对角化。

(2) 若 $a_{11}=a_{22}=\cdots=a_{nn}$，并且至少有一个 $a_{kl}\neq0\ (l>k)$，则 $A$ 不可以对角化.

>设 $a_{11}=a_{22}=\cdots=a_{nn}=\lambda$，则 $A-\lambda I$ 是一个上三角阵，其主对角线上的元素全为 $0$，因此 $\det(A-\lambda I)=0$，所以 $\lambda$ 是 $A$ 的唯一特征值。
>
>$|A-\lambda I|=0$.
>
>由于至少有一个 $a_{kl}\neq0\ (l>k)$，因此 $A-\lambda I$ 的秩小于 $n-1$，所以 $\lambda$ 的几何重数小于其代数重数。
>
>因此 $A$ 不可以对角化。

**15.** 设 $A$ 为 $n$ 阶矩阵，$\alpha_1,\alpha_2,\cdots,\alpha_n$ 为 $n$ 维非零列向量，

$$
A\alpha_j=\alpha_{j+1},\quad j=1,2,\cdots,n-1,\qquad A\alpha_n=0.
$$

证明：

(1) 向量组 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关.

>设 $k_1\alpha_1+k_2\alpha_2+\cdots+k_n\alpha_n=0$.
>
>将此等式左乘 $A$，则 $k_1A\alpha_1+k_2A\alpha_2+\cdots+k_nA\alpha_n=k_1\alpha_2+k_2\alpha_3+\cdots+k_{n-1}\alpha_n=0$.
>
>继续左乘 $A$，则 $k_1\alpha_3+k_2\alpha_4+\cdots+k_{n-2}\alpha_n=0$.
>
>因此，$k_1\alpha_n=0$.
>
>由于 $\alpha_n\neq0$，所以 $k_1=0$.
>
>同理，$k_2=k_3=\cdots=k_n=0$.
>
>因此 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关.

(2) $A$ 不可以对角化.

>由于 $A^n\alpha_1=0$，因此 $A^n=0$。因此 $A$ 为幂零矩阵，其特征值均为 $0$.
>
>因此 $\lambda=0$ 的代数重数为 $n$，而 $A\neq0$，所以 $\lambda=0$ 的几何重数小于 $n$。
>
>因此 $A$ 不可以对角化. 