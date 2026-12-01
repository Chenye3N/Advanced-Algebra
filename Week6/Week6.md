1. 判断下述线性方程组是否有解有解时求其全部解。

(1).
$\left\{\begin{array}{l}x_1 + x_2 + 2x_3 = 9\\2x_1 + 2x_2 - 3x_3 = 11 \\3x_1 + 6x_2-6x_3 = 0 \\4x_1 + 9x_2 - 11x_3 = -8\end{array}\right.$

>取前三组方程，$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}1&1&2&9\\2&2&-3&11\\3&6&-6&0\end{pmatrix}\\&\xrightarrow{\frac 13r_3,r_2-2r_1}\begin{pmatrix}1&1&2&9\\0&0&-7&-7\\1&2&-2&0\end{pmatrix}\\&\xrightarrow{r_3-r_1,-\frac 17r_2}\begin{pmatrix}1&1&2&9\\0&0&1&1\\0&1&-4&-9\end{pmatrix}\\&\xrightarrow{r_3+4r_2}\begin{pmatrix}1&1&2&9\\0&0&1&1\\0&1&0&-5\end{pmatrix}\\&\xrightarrow{r_1-2r_2-r_3}\begin{pmatrix}1&0&0&12\\0&0&1&1\\0&1&0&-5\end{pmatrix}\end{aligned}$$
>
>解得 $\overrightarrow{x}=\begin{bmatrix}12\\-5\\1\end{bmatrix}$
>
>代入第四个方程，$4x_1+9x_2-11x_3=48-45-11=-8$，因此方程组的解为 $\overrightarrow{x}=\begin{bmatrix}12\\-5\\1\end{bmatrix}$.


(2). $
\left\{
\begin{array}{l}
x_1 + x_2 - 2x_4 = -6 \\
4x_1 - x_2 - x_3 - x_4 = 1 \\
3x_1 - x_2 - x_3 = 3
\end{array}
\right.
$

>$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}1&1&0&-2&-6\\4&-1&-1&-1&1\\3&-1&-1&0&3\end{pmatrix}\\&\xrightarrow{r_2-4r_1,r_3-3r_1}\begin{pmatrix}1&1&0&-2&-6\\0&-5&-1&7&25\\0&-4&-1&6&21\end{pmatrix}\\&\xrightarrow{r_2,-\frac 15r_2}\begin{pmatrix}1&1&0&-2&-6\\0&1&\frac 15&-\frac 75&-5\\0&-4&-1&6&21\end{pmatrix}\\&\xrightarrow{r_3+4r_2}\begin{pmatrix}1&1&0&-2&-6\\0&1&\frac 15&-\frac 75&-5\\0&0&-\frac 15&\frac 25&1\end{pmatrix}\\&\xrightarrow{-5r_3,5r_2}\begin{pmatrix}1&1&0&-2&-6\\0&5&1&-7&-25\\0&0&1&-2&-5\end{pmatrix}\\&\xrightarrow{\frac 15(r_2-r_3)}\begin{pmatrix}1&1&0&-2&-6\\0&1&0&-1&-4\\0&0&1&-2&-5\end{pmatrix}\\&\xrightarrow{r_1-r_2}\begin{pmatrix}1&0&0&-1&-2\\0&1&0&-1&-4\\0&0&1&-2&-5\end{pmatrix}\end{aligned}$$
>
>解得：$\overrightarrow{x}=\begin{bmatrix}-2\\-4\\-5\\0\end{bmatrix}+c\begin{bmatrix}-1\\-1\\-2\\1\end{bmatrix}$，其中 $c \in \mathbb{R}$.
>
>

(3). $
\left\{
\begin{array}{l}
x_1 + x_2 - 2x_3 + 3x_4 = 0 \\
2x_1 + x_2 - 6x_3 + 4x_4 = -1 \\
x_1 - x_2 - 6x_3 - x_4 = b
\end{array}
\right. $，其中 $ b \in \mathbb{R} $ 为参数.

>$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}1&1&-2&3&0\\2&1&-6&4&-1\\1&-1&-6&-1&b\end{pmatrix}\\&\xrightarrow{r_2-2r_1,r_3-r_1}\begin{pmatrix}1&1&-2&3&0\\0&-1&-2&-2&-1\\0&-2&-4&-4&b\end{pmatrix}\\&\xrightarrow{-r_2,r_3+2r_2}\begin{pmatrix}1&1&-2&3&0\\0&1&2&2&1\\0&0&0&0&(b-2)\end{pmatrix}\\&\xrightarrow{r_1-r_2}\begin{pmatrix}1&0&-4&1&-1\\0&1&2&2&1\\0&0&0&0&(b-2)\end{pmatrix}\end{aligned}$$
>
>当 $b\not=2$ 时，方程组无解；
>
>当 $b=2$ 时，方程组有无穷多解，解为 $\overrightarrow{x}=\begin{bmatrix}-1\\1\\0\\0\end{bmatrix}+c\begin{bmatrix}4\\-2\\1\\0\end{bmatrix}+d\begin{bmatrix}-1\\-2\\0\\1\end{bmatrix}$，其中 $c,d \in \mathbb{R}$.

2. 设有向量组 $(\mathbf{I}):\alpha_{1} = \begin{bmatrix}2\\-1\\3\\5\end{bmatrix},\alpha_{2} = \begin{bmatrix}3\\-2\\3\\4\end{bmatrix},\alpha_{3} = \begin{bmatrix}4\\-1\\2\\1\end{bmatrix},\alpha_{4} = \begin{bmatrix}1\\-2\\4\\8\end{bmatrix}.$ 问向量$\beta = \begin{bmatrix}-3\\1\\1\\5\end{bmatrix}$ 能否由向量组 $(\mathbf{I})$ 线性表示？如果可以,给出一个具体的线性表示.

>设 $\beta = k_1\alpha_1 + k_2\alpha_2 + k_3\alpha_3 + k_4\alpha_4$，则有方程组：
>
>$$\left\{\begin{array}{l}2k_1 + 3k_2 + 4k_3 + k_4 = -3 \\-k_1 - 2k_2 - k_3 - 2k_4= 1 \\3k_1 + 3k_2 + 2k_3 + 4k_4 = 1 \\5k_1 + 4k_2 + k_3 + 8k_4 = 5\end{array}\right.$$
>
>$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}2&3&4&1&-3\\-1&-2&-1&-2&1\\3&3&2&4&1\\5&4&1&8&5\end{pmatrix}\\&\xrightarrow{\frac 13r_3,r_2+r_1,r_4-\frac 53r_3}\begin{pmatrix}2&3&4&1&-3\\0&-1&1&-1&-2\\1&1&\frac 23&\frac 43&\frac 13\\0&-\frac 5{3}&-\frac {11}{3}&\frac {28}{3}&\frac {22}{3}\end{pmatrix}\\&\xrightarrow{r_3-\frac 12r_1,r_4+\frac 5{3}r_2}\begin{pmatrix}2&3&4&1&-3\\0&-1&1&-1&-2\\0&-\frac 12&-\frac 23&\frac 13&\frac {11}{6}\\0&0&-2&-3&-8\end{pmatrix}\\&\xrightarrow{r_2+r_3,r_4+\frac 43r_3}\begin{pmatrix}2&3&4&1&-3\\0&-1&\frac 13&-\frac 23&-\frac 1{12}\\0&-\frac 12&-\frac 23&\frac 13&\frac {11}{6}\\0&0&-2&-3&-8\end{pmatrix}\\&\xrightarrow{-2r_4,r_3+\frac 13r_2}\begin{pmatrix}2&3&4&1&-3\\0&-1&\frac 13&-\frac 23&-\frac 1{12}\\0&0&-1&0&-3\\0&0&1&\frac 32&4\end{pmatrix}\\&\xrightarrow{r_4+r_3}\begin{pmatrix}2&3&4&1&-3\\0&-1&\frac 13&-\frac 23&-\frac 1{12}\\0&0&-1&0&-3\\0&0&0&\frac 32&1\end{pmatrix}\\&\xrightarrow{\frac 23r_4}\begin{pmatrix}2&3&4&1&-3\\0&-1&\frac 13&-\frac 23&-\frac 1{12}\\0&0&-1&0&-3\\0&0&0&1&\frac 23\end{pmatrix}\\&\xrightarrow{r_3+r_4,r_2+\frac 23r_4,r_1-r_4}\begin{pmatrix}2&3&4&0&-5\\0&-1&\frac 13&0&-\frac 1{12}\\0&0&-1&0&-3\\0&0&0&1&\frac 23\end{pmatrix}\\&\xrightarrow{r_2+\frac 13r_3,r_1+4r_3}\begin{pmatrix}2&3&0&0&7\\0&-1&0&0&-\frac {37}{12}\\0&0&-1&0&-3\\0&0&0&1&\frac 23\end{pmatrix}\\&\xrightarrow{-r_2,r_1-\frac 32r_2}\begin{pmatrix}2&0&0&0&\frac {13}{8}\\0&1&0&0&\frac {37}{12}\\0&0&-1&0&-3\\0&0&0&1&\frac 23\end{pmatrix}\\&\xrightarrow{\frac 12r_1,-r_3}\begin{pmatrix}1&0&0&0&\frac {13}{16}\\0&1&0&0&\frac {37}{12}\\0&0&1&0&3\\0&0&0&1&\frac 23\end{pmatrix}\end{aligned}$$
>
>即：$\beta=\dfrac {13}{16}\alpha_1 + \dfrac {37}{12}\alpha_2 + 3\alpha_3 + \dfrac 23\alpha_4$，因此 $\beta$ 可以由向量组 $(\mathbf{I})$ 线性表示。

3. 设有两个向量组 $(\mathbf{I}):\alpha_{1} = \begin{bmatrix}1\\0\\0\\0\end{bmatrix},\alpha_{2} = \begin{bmatrix}1\\0\\1\\1\end{bmatrix},\alpha_{3} = \begin{bmatrix}1\\3\\-2\\-2\end{bmatrix},(\mathbf{II}):\beta_{1} = \begin{bmatrix}2\\-1\\3\\3\end{bmatrix},\beta_{2} = \begin{bmatrix}0\\1\\-1\\-1\end{bmatrix},$ 证明: $(\mathbf{I})\cong(\mathbf{II})$ .

>$\beta_1=\alpha_1+\alpha_2-\alpha_3,\beta_2=\alpha_1-\alpha_2$.
>
>因此 $(\mathbf{II})$ 可以被 $(\mathbf{I})$ 线性表示。
>
>$\alpha_1=\dfrac 12\beta_1+\dfrac 32\beta_2,\alpha_2=\dfrac 12\beta_1+\dfrac 12\beta_2,\alpha_3=\dfrac 12\beta_1+\dfrac 72\beta_2$.
>
>因此 $(\mathbf{I})$ 可以被 $(\mathbf{II})$ 线性表示。
>
>因此 $(\mathbf{I})\cong(\mathbf{II})$.

4. 当 $\lambda,\mu$ 为何值时，线性方程组
$$
\left\{
\begin{array}{l}
x_1 + x_2 + x_3 + x_4 = 0 \\
x_1 + 3x_2 + 5x_3 + 5x_4 = 2 \\
-x_2 + (\lambda - 3)x_3 - 2x_4 = \mu \\
3x_1 + 2x_2 + x_3 + \lambda x_4 = -1
\end{array}
\right.
$$
分别有唯一解？无解？有无穷多解？并在有无穷多组解时求出其通解（即所有的解）。

>当 $\lambda = 1$ 时，
>
>$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}1&1&1&1&0\\1&3&5&5&2\\0&-1&-2&-2&\mu\\3&2&1&1&-1\end{pmatrix}\\&\xrightarrow{r_2-r_1,r_4-3r_1}\begin{pmatrix}1&1&1&1&0\\0&2&4&4&2\\0&-1&-2&-2&\mu\\0&-1&-2&-2&-1\end{pmatrix}\\&\xrightarrow{\frac12r_2,r_3+r_2,r_4+r_2}\begin{pmatrix}1&1&1&1&0\\0&1&2&2&1\\0&0&0&0&\mu+1\\0&0&0&0&-3\end{pmatrix}\end{aligned}$$
>
>则方程组无解。
>
>当 $\lambda \neq 1$ 时，
>
>$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}1&1&1&1&0\\1&3&5&5&2\\0&-1&\lambda-3&-2&\mu\\3&2&1&\lambda&-1\end{pmatrix}\\&\xrightarrow{r_2-r_1,r_4-3r_1}\begin{pmatrix}1&1&1&1&0\\0&2&4&4&2\\0&-1&\lambda-3&-2&\mu\\0&-1&-2&\lambda-3&-1\end{pmatrix}\\&\xrightarrow{\frac12r_2,r_3+r_2,r_4+r_2}\begin{pmatrix}1&1&1&1&0\\0&1&2&2&1\\0&0&\lambda-1&0&\mu+1\\0&0&0&\lambda-1&0\end{pmatrix}\\&\xrightarrow{\frac{1}{\lambda-1}r_4,r_2-r_4,r_1-r_4}\begin{pmatrix}1&1&1&0&0\\0&1&2&0&1\\0&0&\lambda-1&0&\mu+1\\0&0&0&1&0\end{pmatrix}\\&\xrightarrow{\frac1{\lambda-1}r_3,r_2-2r_3,r_1-r_3}\begin{pmatrix}1&1&0&0&-\frac{\mu+1}{\lambda-1}\\0&1&0&0&\frac{\lambda-2\mu-3}{\lambda-1}\\0&0&1&0&\frac{\mu+1}{\lambda-1}\\0&0&0&1&0\\\end{pmatrix}\\&\xrightarrow{r_1-r_2}\begin{pmatrix}1&0&0&0&\frac{\mu-\lambda+2}{\lambda-1}\\0&1&0&0&\frac{\lambda-2\mu-3}{\lambda-1}\\0&0&1&0&\frac{\mu+1}{\lambda-1}\\0&0&0&1&0\\\end{pmatrix}\end{aligned}$$
>
>$\mathbf{x}=\begin{bmatrix}\frac{\mu-\lambda+2}{\lambda-1}\\\frac{\lambda-2\mu-3}{\lambda-1}\\\frac{\mu+1}{\lambda-1}\\0\end{bmatrix}$.

5. 已知线性方程组
$$
(\mathbf{I})\left\{
\begin{array}{l}
x_{1} + x_{2} + x_{3} = 0, \\
x_{1} + 2x_{2} + a x_{3} = 0, \\
x_{1} + 4x_{2} + a^{2}x_{3} = 0
\end{array}
\right.
$$
与线性方程组 $(\mathbf{II}) x_{1} + 2x_{2} + x_{3} = a - 1$ 有公共解，求 $a$ 的值以及所有公共解。

>若 $\det(A)=0$，则 $a^2-3a+2=0$，解得 $a=1$ 或 $a=2$。
>
>当 $a=1$ 时，
>
>$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}1&1&1&0\\1&2&1&0\\1&4&1&0\end{pmatrix}\\&\xrightarrow{r_2-r_1,r_3-r_1}\begin{pmatrix}1&1&1&0\\0&1&0&0\\0&3&0&0\end{pmatrix}\\&\xrightarrow{r_3-3r_2,r_1-r_2}\begin{pmatrix}1&0&1&0\\0&1&0&0\\0&0&0&0\end{pmatrix}\end{aligned}$$
>
>则 $\mathbf x=c\begin{bmatrix}1\\0\\-1\end{bmatrix},c\in\mathbb{R}$.
>
>此时 $c-c=0$ 恒符合 $(\mathbf{II})$。
>
>当 $a=2$ 时，
>
>$$\begin{aligned}\bar A=[A|\overrightarrow\beta]&=\begin{pmatrix}1&1&1&0\\1&2&2&0\\1&4&4&0\end{pmatrix}\\&\xrightarrow{r_2-r_1,r_3-r_1}\begin{pmatrix}1&1&1&0\\0&1&1&0\\0&3&3&0\end{pmatrix}\\&\xrightarrow{r_3-3r_2,r_1-r_2}\begin{pmatrix}1&0&0&0\\0&1&1&0\\0&0&0&0\end{pmatrix}\end{aligned}$$
>
>则 $\mathbf x=c\begin{bmatrix}0\\1\\-1\end{bmatrix},c\in\mathbb{R}$.
>
>此时 $2c-c=1$，解得 $c=1$。
>
>若 $\det(A)\neq0$，则方程组存在唯一解。
>
>注意到 $\begin{cases}x_1=0\\x_2=0\\x_3=0\end{cases}$ 为方程组的解，代入 $(\mathbf{II})$，解得 $a=1$，不符合条件 $\det(A)\neq0$，舍。

6. 若关于 $m,n$ 的方程组
$
\left\{
\begin{array}{l}
am + bn = 13 \\
2m - bn = -2
\end{array}
\right.
$ 与 $
\left\{
\begin{array}{l}
3m + n = 5 \\
am - bn = -1
\end{array}
\right.
$
有相同的解，求 $a,b$ 的值。

>由 $am+bn=13,am-bn=-1$，
>
>得到 $am=6$.
>
>由 $am+bn=13,2m-bn=-2$，
>
>得到 $(a+2)m=11$。
>
>两式联立，解得 $\begin{cases}a=\dfrac{12}5\\\\m=\dfrac52\end{cases}$。
>
>代入原方程组，解得 $\begin{cases}b=-2\\\\n=-\dfrac52\end{cases}$
>
>因此 $a=\dfrac{12}5,b=-2$。

7. 设 $a_{1},a_{2},\dots,a_{n}$ 为 $n$ 个互不相等的数，求解下述非齐次线性方程组：

$$
\left\{
\begin{array}{l}
a_1^{n-1}x_1 + a_1^{n-2}x_2 + \cdots + a_1x_{n-1} + x_n = -a_1^n \\
a_2^{n-1}x_1 + a_2^{n-2}x_2 + \cdots + a_2x_{n-1} + x_n = -a_2^n \\
\vdots \\
a_n^{n-1}x_1 + a_n^{n-2}x_2 + \cdots + a_nx_{n-1} + x_n = -a_n^n
\end{array}
\right.
$$

>由克莱默法则，$x_i=\dfrac{\det(A_i(\beta))}{\det(A)}$，其中 $A_i(\beta)$ 指 $A$ 中第 $i$ 列被 $\beta$ 替换后的矩阵。
>
>因此 $x_i=\dfrac{(-1)^i\sum\limits_{1\le p_1<p_2<\dots<p_i\le n}a_{p_1}a_{p_2}\dots a_{p_i}\prod\limits_{1\le i<j\le n}(a_i-a_j)}{\prod\limits_{1\le i<j\le n}(a_i-a_j)}=(-1)^i\sum\limits_{1\le p_1<p_2<\dots<p_i\le n}a_{p_1}a_{p_2}\dots a_{p_i}$.

8. 判断下列向量组的线性相关性。

(1). $\alpha_{1} = (6,2,4,9),\alpha_{2} = (3,1,5,4),\alpha_{3} = (1,8,3,0).$ 

>取每个向量的前 $3$ 个数组成方阵 $A$，则 $A=\begin{pmatrix}6&2&4\\3&1&5\\1&8&3\end{pmatrix}$。
>
>$\det(A)=\begin{vmatrix}6&2&4\\3&1&5\\1&8&3\end{vmatrix}=6\times1\times3+2\times5\times1+4\times3\times8-4\times1\times1-6\times5\times8-2\times3\times3=18+10+96-4-240-18=-138\not=0$。
>
>因此 $\alpha_1,\alpha_2,\alpha_3$ 线性无关。

(2). $\alpha_{1} = (2,1,3,2),\alpha_{2} = (4,2,0,1),\alpha_{3} = (8,4,6,5).$

>注意到存在不全为 $0$ 的整数 $2,1,-1$，使得 $2\alpha_1+\alpha_2-\alpha_3=\mathbf0$，
>
>因此 $\alpha_1,\alpha_2,\alpha_3$ 线性相关，则向量组 $\alpha_{1} - \alpha_{2},\alpha_{3} - \alpha_{2},\alpha_{1} + \alpha_{3}$ 线性无关。


9. 证明：若 $n$ 维向量组 $\alpha_{1},\alpha
>若向量组 $\alpha_1-\alpha_2,\alpha_3-\alpha_2,\alpha_1+\alpha_3$ 线性相关，
>
>设 $k_1(\alpha_1-\alpha_2)+k_2(\alpha_3-\alpha_2)+k_3(\alpha_1+\alpha_3)=\mathbf 0$，$k_1k_2k_3\not=0$.
>
>展开后得 $(k_1+k_3)\alpha_1+(-k_1-k_2)\alpha_2+(k_2+k_3)\alpha_3=\mathbf0$.
>
>而 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，矛盾。
>
>因此向量组 $\alpha_1-\alpha_2,\alpha_3-\alpha_2,\alpha_1+\alpha_3$ 线性相关

10. 证明：$n$ 维向量组 $\{\alpha_{i} = (1,i,i^{2},\dots,i^{n - 1}),i = 1,2,\dots,r,r\leq n\}$ 线性无关。

>将 $n$ 个向量按列组成方阵 $A$，则 $A=\begin{pmatrix}1&1&\cdots&1\\1&2&\cdots&n\\1^2&2^2&\cdots&n^2\\\vdots&\vdots&\cdots&\vdots\\1^{n-1}&2^{n-1}&\cdots&n^{n-1}\end{pmatrix}$.
>
>容易看出 $A$ 为范德蒙德行列式，则 $\det(A)=\prod\limits_{1\le i<j\le n}(j-i)=\prod\limits_{i=1}^{n}i^{n-i}\not=0$.
>
>因此 $n$ 维向量组 $\{\alpha_{i} = (1,i,i^{2},\dots,i^{n - 1}),i = 1,2,\dots,r,r\leq n\}$ 线性无关。

11. 已知向量组 $\alpha_{1},\alpha_{2},\dots,\alpha_{r}$ 线性无关，令 $\beta_{1} = \alpha_{1} + \alpha_{2},\beta_{2} = \alpha_{2} + \alpha_{3},\dots,\beta_{k} = \alpha_{k} + \alpha_{k + 1},\dots,\beta_{r} = \alpha_{r} + \alpha_{1},$ 讨论向量组 $\beta_{1},\beta_{2},\dots,\beta_{r}$ 的线性相关性。

>若 $\beta_1,\beta_2,\dots,\beta_r$ 线性相关，
>
>令 $k_1\beta_1+k_2\beta_2+\dots+k_r\beta_r=\mathbf 0$，$\prod\limits_{i=1}^r k_i\not=0$.
>
>展开后得到 $(k_1+k_r)\alpha_1+(k_2+k_1)\alpha_2+\dots+(k_r+k_{r-1})\alpha_r=\mathbf0$。
>
>当 $r$ 为奇数时，由于向量组 $a_1,a_2,\dots,a_r$ 线性无关。
>
>当 $r$ 为偶数时，令 $a_{i}=-a_{i-1}$，此时 $\beta_1,\beta_2,\dots,\beta_r$ 线性相关。

12. 证明：如果 $n$ 维向量组 $\alpha_{1},\alpha_{2},\dots,\alpha_{s}$ 线性无关，$\alpha_{1},\alpha_{2},\dots,\alpha_{s},\beta$ 线性相关，则向量 $\beta$ 必可以由向量组 $\alpha_{1},\alpha_{2},\dots,\alpha_{s}$ 线性表示，并且表示方法唯一。

>设 $k_1\alpha_1+k_2\alpha_2+\dots+k_s\alpha_s+k\beta=\mathbf0$，
>
>则 $\beta=-(\dfrac{k_1}k\alpha_1+\dfrac{k_2}k\alpha_2+\dots+\dfrac{k_s}k\alpha_s)$。
>
>因此 $\beta$ 可以被 $\alpha_1,\alpha_2,\dots,\alpha_s$ 线性表示。
>
>若表示方式不唯一，令 $p_1\alpha_1+p_2\alpha_2+\dots+p_s\alpha_s+p\beta=\mathbf0$.
>
>则 $\sum\limits_{i=1}^s\dfrac{k_i}k\alpha_i=\sum\limits_{i=1}^s\dfrac{p_i}p$.
>
>$\sum\limits_{i=1}^s(\dfrac{k_i}k-\dfrac{p_i}p)\alpha_i=\mathbf0$.
>
>而 $\alpha_1,\alpha_2,\dots,\alpha_s$ 线性无关，矛盾。
>
>则表示方式唯一。

13. 设 $n$ 维向量 $\beta$ 可以由向量组 $\alpha_{1},\alpha_{2},\dots,\alpha_{s}$ 线性表示，证明：表示方法唯一的充要条件为向量组 $\alpha_{1},\alpha_{2},\dots,\alpha_{s}$ 线性无关。

>充分性：若表示方式不唯一，令 $p_1\alpha_1+p_2\alpha_2+\dots+p_s\alpha_s+p\beta=\mathbf0$.
>
>则 $\sum\limits_{i=1}^s\dfrac{k_i}k\alpha_i=\sum\limits_{i=1}^s\dfrac{p_i}p$.
>
>$\sum\limits_{i=1}^s(\dfrac{k_i}k-\dfrac{p_i}p)\alpha_i=\mathbf0$.
>
>而 $\alpha_1,\alpha_2,\dots,\alpha_s$ 线性无关，矛盾。
>
>则表示方式唯一。
>
>必要性：由于表示方式唯一，若 $\alpha_{1},\alpha_{2},\dots,\alpha_{s}$ 线性相关，
>
>令 $k_1\alpha_1+k_2\alpha_2+\dots+k_s\alpha_s=\mathbf0$.
>
>令 $p_1\alpha_1+p_2\alpha_2+\dots+p_s\alpha_s=\beta$.
>
>两式相加，则 $\beta=(k_1+p_1)\alpha_1+(k_2+p_2)\alpha_2+\dots+(k_s+p_s)\alpha_s$.
>
>表达方式不唯一，矛盾。
>
>因此表示方法唯一的充要条件为向量组 $\alpha_{1},\alpha_{2},\dots,\alpha_{s}$ 线性无关。


14. 设 $n$ 维向量组 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性无关，向量 $\beta$ 不能由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示，证明：

(1). 向量组 $\beta,\beta +\alpha_{1},\beta +\alpha_{2},\beta +\alpha_{3}$ 线性无关；

>若 $\beta,\beta+\alpha_1,\beta+\alpha_2,\beta+\alpha_3$ 线性相关，
>
>令 $k_0\beta+k_1(\beta+\alpha_1)+k_2(\beta+\alpha_2)+k_3(\beta+\alpha_3)=\mathbf0$.
>
>展开得 $\beta=\dfrac{k_1}{k_0+k_1+k_2+k_3}\alpha_1+\dfrac{k_2}{k_0+k_1+k_2+k_3}\alpha_2+\dfrac{k_3}{k_0+k_1+k_2+k_3}\alpha_3$，与 $\beta$ 无法被 $\alpha_1,\alpha_2,\alpha_3$ 线性表示矛盾。
>
>则向量组 $\beta,\beta+\alpha_1,\beta+\alpha_2,\beta+\alpha_3$ 线性无关。

(2). 对于任意常数 $x,y,z$，向量组 $\alpha_1-x\alpha_2,\alpha_2-y\alpha_3,\alpha_3-z\alpha_1$ 线性无关的充要条件为 $x y z\neq 1$。

>充分性：$xyz\not=1$，若向量组 $\alpha_1-x\alpha_2,\alpha_2-y\alpha_3,\alpha_3-z\alpha_1$ 线性相关，
>
>令 $k_1(\alpha_1-x\alpha_2)+k_2(\alpha_2-y\alpha_3)+k_3(\alpha_3-z\alpha_1)=\mathbf0$.
>
>展开得 $(k_1-k_3z)\alpha_1+(k_2-k_1x)\alpha_2+(k_3-k_2y)\alpha_3=\mathbf0$。
>
>由于 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，
>
>则 $\begin{cases}k_1-k_3z=0\\k_2-k_1x=0\\k_3-k_2y=0\end{cases}$
>
>
>则 $k_1=zk_3,k_2=xk_1=xzk_3,k_3=yk_2=xyzk_3$.
>
>易得 $xyz=1$，矛盾。
>
>因此 $xyz\not=1$ 是向量组 $\alpha_1-x\alpha_2,\alpha_2-y\alpha_3,\alpha_3-z\alpha_1$ 线性无关的充分条件。
>
>必要性：向量组 $\alpha_1-x\alpha_2,\alpha_2-y\alpha_3,\alpha_3-z\alpha_1$ 线性无关，若 xyz=1，
>
>则存在 $k_3$，令 $k_2=xzk_3,k_1=zk_3$。
>
>由于 $xyz=1$，则 $\begin{cases}k_1-k_3z=0\\k_2-k_1x=0\\k_3-k_2y=0\end{cases}$
>
>$(k_1-k_3z)\alpha_1+(k_2-k_1x)\alpha_2+(k_3-k_2y)\alpha_3=\mathbf0$.
>
>$k_1(\alpha_1-x\alpha_2)+k_2(\alpha_2-y\alpha_3)+k_3(\alpha_3-z\alpha_1)=\mathbf0$.
>
>与向量组 $\alpha_1-x\alpha_2,\alpha_2-y\alpha_3,\alpha_3-z\alpha_1$ 线性无关矛盾。
>
>因此 $xyz\not=1$ 是向量组 $\alpha_1-x\alpha_2,\alpha_2-y\alpha_3,\alpha_3-z\alpha_1$ 线性无关的必要条件。
>
>综上，向量组 $\alpha_1-x\alpha_2,\alpha_2-y\alpha_3,\alpha_3-z\alpha_1$ 线性无关的充要条件为 $x y z\neq 1$。

15. 给定矩阵 $\mathbf{A} = (a_{ij})_{m\times n}$，其行向量组为 $(\mathbf{I})$：$\alpha_{1},\alpha_{2},\dots,\alpha_{m}$。若齐次线性方程组
$\sum_{j = 1}^{n}a_{ij}x_{j} = 0,\qquad i = 1,2,\dots,m$ 
的解都是方程 $b_{1}x_{1} + b_{2}x_{2} + \dots +b_{n}x_{n} = 0$ 的解，证明：$\beta = (b_{1},b_{2},\dots,b_{n})$ 可以由向量组 $(\mathbf I)$ 线性表示。

>令 $r=\operatorname{rank}(A)$，$\sum_{j = 1}^{n}a_{ij}x_{j} = 0,\qquad i = 1,2,\dots,m$ 
的解为 $N(A)$，$b_{1}x_{1} + b_{2}x_{2} + \dots +b_{n}x_{n} = 0$ 的解为 $N(\beta)$。
>
>若 $\beta$ 无法被向量组 $(\mathbf I)$ 线性表示，
>
>则 $\operatorname{rank}(\begin{pmatrix}A\\\beta\end{pmatrix})=r+1$.
>
>由题意知，$N(A)\subseteq N(\beta)$.
>
>由秩-零化度定理，$\dim N(A)=n-r,\dim N(\begin{pmatrix}A\\\beta\end{pmatrix})=n-(r+1)$.
>
>又因为 $N(A)\subseteq N(\beta)$，则 $N(A)\cap N(\beta)=N(A)$.
>
>但 $\dim N(\begin{pmatrix}A\\\beta\end{pmatrix})=\dim N(A)\cap N(\beta)$，矛盾。
>
>因此 $beta$ 可以被向量组 $(\mathbf I)$ 线性表示。