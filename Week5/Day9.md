### Cramer 法则

1. $m\times n$ 线性方程组：$m$ 指方程个数，$n$ 指未知数个数。

$$
a_{i,1}x_1+a_{i,2}x_2+\cdots+a_{i,n}x_n=b_i,\quad i=1,2,\cdots,m
$$

$$
\begin{cases}
a_{1,1}x_1+a_{1,2}x_2+\cdots+a_{1,n}x_n=b_1,\\
a_{2,1}x_1+a_{2,2}x_2+\cdots+a_{2,n}x_n=b_2,\\
\vdots\\
a_{m,1}x_1+a_{m,2}x_2+\cdots+a_{m,n}x_n=b_m.
\end{cases}
$$

2. $\overrightarrow x=(x_1,x_2,\cdots,x_n)$ 为未知向量，$\overrightarrow b=(b_1,b_2,\cdots,b_m)$ 为常数向量，$A=(a_{i,j})_{m\times n}$ 为系数矩阵。

3. 当 $m=n$ 时，$A$ 为方阵，$\det A\not=0$，则线性方程组存在唯一解。

4. $x_j=\dfrac{\det D_j}{\det D},\quad j=1,2,\cdots,n$，其中 $D_j$ 为将 $D$ 的第 $j$ 列替换为 $\overrightarrow b$ 后的矩阵。

5. $\sum\limits_{k=1}^n a_{i,k}A_{j,k}=D\delta_{i,j}$，其中 $A_{j,k}$ 为 $a_{j,k}$ 的代数余子式。

6. $\overrightarrow b=0$，则线性方程组有非零解的充要条件为 $\det A=0$。
