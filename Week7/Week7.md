**1.** 求向量组 $\alpha_1=(1,-1,3,2)$，$\alpha_2=(3,1,0,2)$，$\alpha_3=(3,0,7,4)$，$\alpha_4=(1,-2,10,4)$ 的一个极大无关组与秩。

>令 $A=\begin{bmatrix}\alpha_1\\\alpha_2\\\alpha_3\\\alpha_4\end{bmatrix}=\begin{bmatrix}
1 & -1 & 3 & 2 \\
3 & 1 & 0 & 2 \\
3 & 0 & 7 & 4 \\
1 & -2 & 10 & 4
\end{bmatrix}$.
>
>$A\xrightarrow{r_2-3r_1,r_3-3r_1,r_4-r_1}\begin{bmatrix}
1 & -1 & 3 & 2 \\
0 & 4 & -9 & -4 \\
0 & 3 & -2 & -2 \\
0 & -1 & 7 & 2
\end{bmatrix}\xrightarrow{r_2\leftrightarrow r_4}\begin{bmatrix}
1 & -1 & 3 & 2 \\
0 & -1 & 7 & 2 \\
0 & 3 & -2 & -2 \\
0 & 4 & -9 & -4
\end{bmatrix}\xrightarrow{r_3+3r_2,r_4+4r_2}\begin{bmatrix}
1 & -1 & 3 & 2 \\
0 & -1 & 7 & 2 \\
0 & 0 & 19 & 4 \\
0 & 0 & -19 & -12
\end{bmatrix}\xrightarrow{r_4+r_3}\begin{bmatrix}
1 & -1 & 3 & 2 \\
0 & -1 & 7 & 2 \\
0 & 0 & 19 & 4 \\
0 & 0 & 0 & -8
\end{bmatrix}$.
>
>则向量组的秩为 $r=4$，极大无关组为 $\{\alpha_1,\alpha_2,\alpha_3,\alpha_4\}$。

**2.** 已知两个向量组

- $(\mathrm I)$：$\alpha_1=(1,2,-3)$，$\alpha_2=(3,0,1)$，$\alpha_3=(9,6,-7)$；
- $(\mathrm{II})$：$\beta_1=(0,1,-1)$，$\beta_2=(a,2,1)$，$\beta_3=(b,1,0)$。

(1) 求向量组 $(\mathrm I)$ 的秩 $r(\mathrm{I})$。

>令 $A=\begin{bmatrix}\alpha_1\\\alpha_2\\\alpha_3\end{bmatrix}=\begin{bmatrix}
1 & 2 & -3 \\
3 & 0 & 1 \\
9 & 6 & -7
\end{bmatrix}$.
>
>$A\xrightarrow{r_2-3r_1,r_3-9r_1}\begin{bmatrix}1&2&-3\\0&-6&10\\0&-12&20\end{bmatrix}\xrightarrow{r_3-2r_2}\begin{bmatrix}1&2&-3\\0&-6&10\\0&0&0\end{bmatrix}$.
>
>因此 $r(\mathrm{I})=2$。

(2) 如果 $r(\mathrm{I})=r(\mathrm{II})$，并且 $\beta_3$ 可以由 $(\mathrm I)$ 线性表示，求常数 $a,b$ 的值。

>令 $B=\begin{bmatrix}\beta_1\\\beta_2\\\beta_3\end{bmatrix}=\begin{bmatrix}0&1&-1\\a&2&1\\b&1&0\end{bmatrix}$.
>
>$B\xrightarrow{r_2-ar_1,r_3-br_1}\begin{bmatrix}0&1&-1\\a&2-a&1+a\\b&1-b&b\end{bmatrix}\xrightarrow{r_2\leftrightarrow r_1}\begin{bmatrix}a&2-a&1+a\\0&1&-1\\b&1-b&b\end{bmatrix}\xrightarrow{r_3-\frac{b}{a}r_2}\begin{bmatrix}a&2-a&1+a\\0&1&-1\\0&1-\frac{b}{a}&b+\frac{b}{a}\end{bmatrix}\xrightarrow{r_3-(1-\frac{b}{a})r_2}\begin{bmatrix}a&2-a&1+a\\0&1&-1\\0&0&b+\frac{b}{a}+1\end{bmatrix}$.
>
>由于 $r(\mathrm{II})=r(\mathrm{I})=2$，所以 $B$ 的秩为 $2$，即 $b+\dfrac ba+1=0$.
>
>又因为 $\beta_3$ 可以由 $(\mathrm I)$ 线性表示，取 $(\mathrm I)$ 的一个极大无关组 $\alpha_1,\alpha_2$，所以 $\beta_3=k_1\alpha_1+k_2\alpha_2$，即
>
>$$
>\begin{cases}
>k_1+3k_2=b,\\
>2k_1+0k_2=1,\\
>-3k_1+k_2=0.
>\end{cases}
>$$
>
>解得：$\begin{cases}
>k_1=\frac{1}{2},\\
>k_2=\frac{3}{2},\\
>b=-1.
>\end{cases}$
>
>由于 $b=-1$，所以 $-1+\dfrac{-1}{a}+1=0\Rightarrow a=-1$。
>
>因此 $a=-1$，$b=-1$。

**3.** 已知向量组 $\alpha_1,\alpha_2,\alpha_3,\alpha_5$ 的秩为 $3$，向量组 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 的秩为 $4$，求向量组 $\alpha_1,\alpha_2,\alpha_3,\alpha_5+\alpha_4$ 的秩。

>向量组 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 的秩为 $4$，
>
>所以 $\alpha_1,\alpha_2,\alpha_3$ 线性无关。
>
>因为向量组 $\alpha_1,\alpha_2,\alpha_3,\alpha_5$ 的秩为 $3$，
>
>由于 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，$\alpha_5$ 可以由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示。
>
>令 $\alpha_5=k_1\alpha_1+k_2\alpha_2+k_3\alpha_3$，其中 $k_1,k_2,k_3$ 为常数且 $k_1k_2k_3\not=0$.
>
>$\alpha_4+\alpha_5=(k_1\alpha_1+k_2\alpha_2+k_3\alpha_3)+\alpha_4$ 不能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示。
>
>因此 $\alpha_1,\alpha_2,\alpha_3,\alpha_4+\alpha_5$ 线性无关，即向量组 $\alpha_1,\alpha_2,\alpha_3,\alpha_5+\alpha_4$ 的秩为 $4$。




**4.** 已知向量组 $(\mathrm{I})$：$\alpha_1,\alpha_2,\cdots,\alpha_r$ 以及向量组 $(\mathrm{II})$：$\beta_1,\beta_2,\cdots,\beta_r$，其中

$$
\beta_k=\alpha_1+\cdots+\alpha_{k-1}+\alpha_{k+1}+\cdots+\alpha_r,\qquad k=1,2,\cdots,r.
$$

证明：$r(\mathrm{I})=r(\mathrm{II})$。

>由题意得，向量组 $(\mathrm{II})$ 中的每个向量 $\beta_k$ 都可以由向量组 $(\mathrm{I})$ 中的向量线性表示。
>
>令 $\alpha=\sum\limits_{i=1}^{r}\alpha_i$.
>
>则 $\sum\limits_{i=1}^r\beta_i=(r-1)\alpha$，则 $\alpha_i=\alpha-\beta_i=\dfrac{\sum\limits_{j=1}^r\beta_j}{r-1}-\beta_i$.
>
>因此 $\alpha_i$ 可以由向量组 $(\mathrm{II})$ 中的向量线性表示。
>
>因此 $(\mathrm{I})\cong(\mathrm{II})$，所以 $r(\mathrm{I})=r(\mathrm{II})$.

**5.** 设有向量组 $(\mathrm{I})$：$\alpha_1,\alpha_2,\cdots,\alpha_s$ 和向量组 $(\mathrm{II})$：$\beta_1,\beta_2,\cdots,\beta_t$，且 $(\mathrm{I})\cong(\mathrm{II})$。证明：若 $(\mathrm{I})$ 和 $(\mathrm{II})$ 相互线性表示的方法唯一，则 $(\mathrm{I})$ 和 $(\mathrm{II})$ 均为线性无关组。

>若 $(\mathrm{I})$ 不为线性无关组，
>
>则存在 $\alpha_x$，$\alpha_x=\sum\limits_{i=1,i\not=x}^{s}k_i\alpha_i$，其中 $k_i$ 为常数.
>
>令 $\beta_y=\sum\limits_{i=1,i\not=x}^{s}l_i\alpha_i$，其中 $l_i$ 为常数.
>
>不失一般性地，$\alpha_1=\dfrac{1}{k_1}(\alpha_x-\sum\limits_{i=2,i\not=x}^{s}k_i\alpha_i)$.
>
>则 $\beta_y=\sum\limits_{i=1,i\not=x}^{s}l_i\alpha_i=\sum\limits_{i=2,i\not=x}^{s}l_i\alpha_i+l_1\dfrac{1}{k_1}(\alpha_x-\sum\limits_{i=2,i\not=x}^{s}k_i\alpha_i)=l_1\dfrac{1}{k_1}\alpha_x+\sum\limits_{i=2,i\not=x}^{s}(l_i-l_1\dfrac{k_i}{k_1})\alpha_i$.
>
>与 $(\mathrm{I})$ 和 $(\mathrm{II})$ 相互线性表示的方法唯一矛盾。
>
>因此 $(\mathrm{I})$ 为线性无关组。
>
>同理可证 $(\mathrm{II})$ 为线性无关组。

**6.** 求下列矩阵的秩，其中

$$
A_1=\begin{bmatrix}
0 & 1 & 1 & -1 & 2\\
0 & 2 & -2 & -2 & 0\\
0 & -1 & -1 & 1 & 1\\
1 & 1 & 0 & 1 & -1
\end{bmatrix};\quad
A_2=\begin{bmatrix}
1 & -1 & 2 & 1 & 0\\
2 & -2 & 4 & -2 & 0\\
3 & 0 & 6 & -1 & 1\\
0 & 3 & 0 & 0 & 1
\end{bmatrix};\quad
A_3=\begin{bmatrix}
1 & 0 & -1\\
a & 0 & b\\
-1 & 0 & 1
\end{bmatrix}.
$$

>$A_1\xrightarrow{r_2-2r_1,r_3+r_1,r_4}\begin{bmatrix}0&1&1&-1&2\\0&0&-4&0&-4\\0&0&0&0&3\\1&1&0&1&-1\end{bmatrix}\xrightarrow{r_4-r_1}\begin{bmatrix}0&1&1&-1&2\\0&0&-4&0&-4\\0&0&0&0&3\\1&0&-1&2&-3\end{bmatrix}\xrightarrow{r_2\leftrightarrow r_3}\begin{bmatrix}0 & 1 & 1 & -1 & 2 \\ 0 & 0 & 0 & 0 & 3 \\ 0 & 0 & -4 & 0 & -4 \\ 1 & 0 & -1 & 2 & -3\end{bmatrix}\xrightarrow{r_3+\frac{4}{3}r_2}\begin{bmatrix}0 & 1 & 1 & -1 & 2 \\ 0 & 0 & 0 & 0 & 3 \\ 0 & 0 & -4 & 0 & -4 \\ 1 & 0 & -1 & 2 & -3\end{bmatrix}\rightarrow\begin{bmatrix}1&0&-1&2&3\\0&1&1&-1&2\\0&0&-1&0&-4\\0&0&0&0&3\end{bmatrix}$.
>
>因此 $r(A_1)=4$.
>
>$A_2\xrightarrow{r_2-2r_1,r_3-3r_1}\begin{bmatrix}1&-1&2&1&0\\0&0&0&-4&0\\0&3&0&0&1\\0&3&0&0&1\end{bmatrix}\xrightarrow{r_3-r_4}\begin{bmatrix}1&-1&2&1&0\\0&0&0&-4&0\\0&3&0&-4&1\\0&3&0&0&1\end{bmatrix}\xrightarrow{r_3-r_2,r_4-r_3}\begin{bmatrix}1&-1&2&1&0\\0&0&0&-4&0\\0&3&0&0&1\\0&0&0&0&0\end{bmatrix}$.
>
>因此 $r(A_2)=3$.
>
>$A_3\xrightarrow{r_2-ar_1,r_3+r_1}\begin{bmatrix}1&0&-1\\0&0&a+b\\0&0&0\end{bmatrix}$.
>
>因此 $r(A_3)=\begin{cases}
>2,&a+b\not=0,\\
>1,&a+b=0.
>\end{cases}$

**7.** 求下列线性方程组的结构解：

$$
(1)\ \begin{cases}
x_1-x_2=1\\
x_2-x_3=-1\\
x_3-x_4=1\\
x_4-x_5=1\\
x_5-x_1=-2

\end{cases},\qquad
(2)\ \begin{cases}
x_1+x_2-3x_3-x_4=1\\
3x_1-x_2-3x_3+4x_4=4\\
x_1+5x_2-9x_3-8x_4=0
\end{cases}
$$

>(1).由最后一式，$x_1=x_5+2$.
>
>代入第一式，得 $x_5+2-x_2=1\Rightarrow x_2=x_5+1$.
>
>代入第二式，得 $x_5+1-x_3=-1\Rightarrow x_3=x_5+2$.
>
>代入第三式，得 $x_5+2-x_4=1\Rightarrow x_4=x_5+1$.
>
>因此 $\overrightarrow{x}=\begin{bmatrix}x_1\\x_2\\x_3\\x_4\\x_5\end{bmatrix}=\begin{bmatrix}2\\1\\2\\1\\0\end{bmatrix}+x_5\begin{bmatrix}1\\1\\1\\1\\1\end{bmatrix}$，其中 $x_5$ 为任意实数。
>
>(2).将方程组写成矩阵形式：
>
>$$
>\begin{aligned}
>\bar A=[A|\overrightarrow{b}]=\begin{bmatrix}1&1&-3&-1&1\\3&-1&-3&4&4\\1&5&-9&-8&0\end{bmatrix}&\xrightarrow{r_2-3r_1,r_3-r_1}\begin{bmatrix}1&1&-3&-1&1\\0&-4&6&7&1\\0&4&-6&-7&-1\end{bmatrix}\\&\xrightarrow{r_3+r_2}\begin{bmatrix}1&1&-3&-1&1\\0&-4&6&7&1\\0&0&0&0&0\end{bmatrix}\\&\xrightarrow{-\frac14r_2}\begin{bmatrix}1 & 1 & -3 & -1 & 1 \\ 0 & 1 & -\frac32 & -\frac74 & -\frac14 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}
>
>\end{aligned}
>$$
>
>因此 $\overrightarrow{x}=\begin{bmatrix}x_1\\x_2\\x_3\\x_4\end{bmatrix}=\begin{bmatrix}-\frac12\\-\frac14\\0\\0\end{bmatrix}+x_3\begin{bmatrix}\frac32\\\frac32\\1\\0\end{bmatrix}+x_4\begin{bmatrix}\frac74\\\frac74\\0\\1\end{bmatrix}$，其中 $x_3,x_4$ 为任意实数。

**8.** 证明：设齐次线性方程组的系数矩阵 $A=(a_{ij})_{s\times n}$ 满足 $r(A)=r\ (r<n)$，$\delta_1,\delta_2,\cdots,\delta_m$ 都是该方程组的解向量，并且 $\delta_1,\delta_2,\cdots,\delta_m$ 构成向量组 $(\mathrm{I})$，证明 $r(\mathrm{I})\le n-r$.

>取 $\eta_1,\eta_2,\cdots,\eta_t$ 为该方程组的基础解系，且 $\eta_1,\eta_2,\cdots,\eta_t$ 构成向量组 $(\mathrm{II})$.
>
>由于 $r(A)=r$，则 $t=n-r$.
>
>由于 $\delta_1,\delta_2,\cdots,\delta_m$ 都是该方程组的解向量，所以 $\delta_1,\delta_2,\cdots,\delta_m$ 都可以由 $\eta_1,\eta_2,\cdots,\eta_t$ 线性表示。
>
>因此 $r(\mathrm{I})\le r(\mathrm{II})=t=n-r$.

**9.** 试讨论三个平面 $x+2y+z=1$，$2x+3y+(a+2)z=3$，$x+ay-2z=0$ 的相互位置关系.

>$\bar A=[A|\overrightarrow{b}]=\begin{bmatrix}1&2&1&1\\2&3&a+2&3\\1&a&-2&0\end{bmatrix}\xrightarrow{r_2-2r_1,r_3-r_1}\begin{bmatrix}1&2&1&1\\0&-1&a&1\\0&a-2&-3&-1\end{bmatrix}\xrightarrow{r_3+(a-2)r_2}\begin{bmatrix}1 & 2 & 1 & 1 \\ 0 & -1 & a & 1 \\ 0 & 0 & a^2-2a-3 & a-3\end{bmatrix}$.
>
>当 $a^2-2a-3=0\Rightarrow a=3$ 或 $a=-1$ 时，$r(A)=2$.
>
>当 $a=3$ 时，原方程组有解，因此三个平面交于一条直线。
>
>当 $a=-1$ 时，原方程组无解，因此三个平面平行。
>
>当 $a^2-2a-3\not=0\Rightarrow a\not=3$ 且 $a\not=-1$ 时，$r(A)=3$，因此三个平面交于一点。

**10.** 问 $\lambda$ 取何值时，线性方程组

$$
\begin{cases}
(2-\lambda)x_1+2x_2-2x_3=1,\\
2x_1+(5-\lambda)x_2-4x_3=2,\\
-2x_1-4x_2+(5-\lambda)x_3=-\lambda-1
\end{cases}
$$

有唯一解、无解、有无穷多解？并在有无穷多解时求其结构解和导出组的基础解系。

>$$\begin{aligned}
>\bar A=[A|\vec b]&=
>\begin{bmatrix}
>2-\lambda&2&-2&1\\
>2&5-\lambda&-4&2\\
>-2&-4&5-\lambda&-\lambda-1
>\end{bmatrix}\\&\xrightarrow{r_1\leftrightarrow r_3}
>\begin{bmatrix}
>-2&-4&5-\lambda&-\lambda-1\\
>2&5-\lambda&-4&2\\
>2-\lambda&2&-2&1
>\end{bmatrix}\\&\xrightarrow{r_2+r_1,\ r_3+r_1}
>\begin{bmatrix}
>-2&-4&5-\lambda&-\lambda-1\\
>0&1-\lambda&1-\lambda&1-\lambda\\
>-\lambda&-2&3-\lambda&-\lambda
>\end{bmatrix}\\&\xrightarrow{r_3-\frac{\lambda}{2}r_1}
>\begin{bmatrix}
>-2&-4&5-\lambda&-\lambda-1\\
>0&1-\lambda&1-\lambda&1-\lambda\\
>0&-2+2\lambda&\dfrac{\lambda^2-7\lambda+6}{2}&\dfrac{\lambda^2-\lambda}{2}
>\end{bmatrix}\\&\xrightarrow{r_3+2r_2}
>\begin{bmatrix}
>-2&-4&5-\lambda&-\lambda-1\\
>0&1-\lambda&1-\lambda&1-\lambda\\
>0&0&\dfrac{(\lambda-1)(\lambda-10)}{2}&\dfrac{(\lambda-1)(\lambda-4)}{2}
>\end{bmatrix}.
>\end{aligned}$$
>
>当 $\lambda=1$ 时，此时 $r(A)=1$，因此原方程组有无穷多解。
>
>$\overrightarrow{x}=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=\begin{bmatrix}1\\0\\0\end{bmatrix}+x_2\begin{bmatrix}-2\\1\\0\end{bmatrix}+x_3\begin{bmatrix}2\\0\\1\end{bmatrix}$.
>
>其中一个基础解系为 $\begin{bmatrix}-2\\1\\0\end{bmatrix}$，$\begin{bmatrix}2\\0\\1\end{bmatrix}$，特解为 $\begin{bmatrix}1\\0\\0\end{bmatrix}$。
>
>当 $\lambda=10$ 时，此时 $r(A)=2$，方程无解。
>
>当 $\lambda\not=1$ 且 $\lambda\not=10$ 时，此时 $r(A)=3$，因此原方程组有唯一解。
>
>$\overrightarrow{x}=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=\begin{bmatrix}\dfrac{-3}{\lambda-10}\\\dfrac{-6}{\lambda-10}\\\dfrac{\lambda-4}{\lambda-10}\end{bmatrix}$.

**11.** 已知非齐次线性方程组

$$
\begin{cases}
x_1+2x_2+x_4=1\\
4x_1+x_2+2x_3+5x_4=-1\\
ax_1+7x_2+2x_3+bx_4=2
\end{cases}
$$

有三个线性无关的解。

(1) 证明：$r(A)=2$。

>由于方程组有三个线性无关的解，
>
>因此 $r(A)=n-3+1=2$.

(2) 求 $a,b$ 的值，以及线性方程组的结构解。

>$$\begin{aligned}
>\bar A=[A|\overrightarrow{b}]=\begin{bmatrix}1&2&0&1&1\\4&1&2&5&-1\\a&7&2&b&2\end{bmatrix}&\xrightarrow{r_3-(3r_1+r_2)}\begin{bmatrix}1&2&0&1&1\\4&1&2&5&-1\\a-7&0&0&b-8&0\end{bmatrix}\\&\xrightarrow{r_2-4r_1}\begin{bmatrix}1&2&0&1&1\\0&-7&2&1&-5\\a-7&0&0&b-8&0\end{bmatrix}\end{aligned}
>$$.
>
>由于 $r(A)=2$，所以 $a-7=0$，$b-8=0$，即 $a=7$，$b=8$.
>
>此时 $\overrightarrow{x}=\begin{bmatrix}x_1\\x_2\\x_3\\x_4\end{bmatrix}=\begin{bmatrix}-\frac37\\\frac57\\0\\0\end{bmatrix}+x_3\begin{bmatrix}-\frac47\\\frac27\\1\\0\end{bmatrix}+x_4\begin{bmatrix}-\frac97\\\frac17\\0\\1\end{bmatrix}$.


**12.** 设 $\eta_1,\eta_2,\cdots,\eta_t$ 是某线性方程组的一组解，$\sum\limits_{i=1}^{t}\mu_i=1$。证明：$\eta_0=\sum\limits_{i=1}^{t}\mu_i\eta_i$ 也是该线性方程组的解。

>设线性方程组 $Ax=\beta$.
>
>将 $\eta_0$ 代入线性方程组，得到 $A\sum\limits_{i=1}^t\mu_i\eta_i=\sum\limits_{i=1}^t\mu_i(A\eta_i)=\sum\limits_{i=1}^t\mu_i\beta=\beta$.
>
>所以 $\eta_0$ 也是该线性方程组的解。

**13.** 证明：含有 $n$ 个未知量 $n+1$ 个方程的线性方程组 $\sum\limits_{j=1}^{n}a_{ij}x_j=b_i,\ i=1,2,\cdots,n+1$ 有解的必要条件是行列式 $D=0$，其中

$$
D=\begin{vmatrix}
a_{11} & a_{12} & \cdots & a_{1n} & b_1\\
a_{21} & a_{22} & \cdots & a_{2n} & b_2\\
\vdots & \vdots & & \vdots & \vdots\\
a_{n1} & a_{n2} & \cdots & a_{nn} & b_n\\
a_{n+1\,1} & a_{n+1\,2} & \cdots & a_{n+1\,n} & b_{n+1}
\end{vmatrix}.
$$

举例说明 $D=0$ 不是充分条件。

>当 $n=2$ 时，令线性方程组为：
>
>$$
>\begin{cases}x_1+x_2=1\\x_1+x_2=1\\x_1+x_2=2\end{cases}
>$$
>
>此时 $D=\begin{vmatrix}1&1&1\\1&1&1\\1&1&2\end{vmatrix}=0$.
>
>因为 $D=0$，但方程组无解。
>
>所以 $D=0$ 不是充分条件。
