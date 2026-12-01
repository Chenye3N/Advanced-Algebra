1.上三角行列式
$$
A=\begin{vmatrix}
a_{1,1}&a_{1,2}&\dots&a_{1,n}\\
0&a_{2,2}&\dots&a_{2,n}\\
\vdots&\ddots&\ddots&\vdots\\
0&\dots&0&a_{n,n}
\end{vmatrix}
$$

$\det(A)=\prod\limits_{i=1}^n a_{i,i}$。

2.行列式的性质

(1).$D=D^\mathsf{T}$，$D^\mathsf{T}=\begin{vmatrix}a_{1,1}&a_{2,1}&\cdots&a_{n,1}\\a_{1,2}&a_{2,2}&\cdots&a_{n,2}\\\vdots&\vdots&\ddots&\vdots\\a_{1,n}&a_{2,n}&\dots&a_{n,n}\end{vmatrix}$。

$D^\mathsf{T}=\det(b_{i,j}),b_{i,j}=a_{j,i}$。

行列式中，行和列的地位等同。

(2).初等行变换

- $r_i\longleftrightarrow r_j$：交换第 $i$ 行和第 $j$ 行。
- $kr_i$：将第 $i$ 行乘 $k$。
- $r_j+kr_i$：第 $i$ 行乘 $k$ 加到第 $j$ 行。

(3).初等列变换

- $c_i\longleftrightarrow c_j$：交换第 $i$ 列和第 $j$ 列。
- $kc_i$：将第 $i$ 列乘 $k$。
- $c_j+kc_i$：第 $i$ 列乘 $k$ 加到第 $j$ 列。

(4).$\begin{vmatrix}*&*&*&*\\ka_1&ka_2&\cdots&ka_n\\*&*&*&*\end{vmatrix}=k\begin{vmatrix}*&*&*&*\\a_1&a_2&\cdots&a_n\\*&*&*&*\end{vmatrix}$。

(5).$\begin{vmatrix}*&*&*&*\\b_1+c_1&b_2+c_2&\cdots&b_n+c_n\\*&*&*&*\end{vmatrix}=\begin{vmatrix}*&*&*&*\\b_1&b_2&\cdots&b_n\\*&*&*&*\end{vmatrix}+\begin{vmatrix}*&*&*&*\\c_1&c_2&\cdots&c_n\\*&*&*&*\end{vmatrix}$。

(6).$D\xrightarrow{r_i\longleftrightarrow r_j}-D$。

- 若 $D$ 两行相同，则 $D=0$。

(7).$D\xrightarrow{r_j+kr_i}D$。

(8).行列式按第 $i$ 行展开：$D=\sum\limits_{j=1}^n a_{i,j}A_{i,j}$。

- $(i,j)$ 元的代数余子式：$A_{i,j}=(-1)^{i+j}M_{i,j}$。