1.不进行具体计算，说明对于如下两个四阶行列式：

$$
D_1=\begin{vmatrix}3&1&6&5\\2&1&4&3\\3&0&4&1\\1&-2&3&-4\end{vmatrix},D_2=\begin{vmatrix}3&1&6&5\\2&1&4&3\\3&0&4&1\\3&1&4&3\end{vmatrix}
$$

$D_2$ 的第四行余子式成立如下关系式：$M_{4,1}+2M_{4,2}+3M_{4,3}+4M_{4,4}+D_1=0$。

>对 $D_1$ 按第 $4$ 行展开，得 $D_1=(-1)^{(1+4)}a_{4,1}M_{4,1}+(-1)^{(2+4)}a_{4,2}M_{4,2}+(-1)^{3+4}a_{4,3}M_{4,3}+(-1)^{(4+4)}a_{4,4}M_{4,4}=-(M_{4,1}+2M_{4,2}+3M_{4,3}+4M_{4,4})$。

2.给定 $n$ 阶行列式 $D=\det(a_{i,j})$，常数 $b\not=0$。设行列式 $D'$ 的 $(i,j)$ 元 $d_{i,j}=b^{i-j}a_{i,j}$，$i,j=1,2,\dots,n$，证明：$D'=D$。

>$D=\sum\limits_{j_1j_2\dots j_n}(-1)^{\tau(j_1j_2\dots j_n)}\prod\limits_{i=1}^n a_{i,j_i}$。
>
>$D'=\sum\limits_{j_1j_2\dots j_n}(-1)^{\tau(j_1j_2\dots j_n)}\prod\limits_{i=1}^n d_{i,j_i}$。
>
>由于 $j_1j_2\dots j_n$ 为 $n$ 的排列，
>
>所以 $\prod\limits_{i=1}^n d_{i,j_i}=\prod\limits_{i=1}^n a_{i,j_i}$。
>
>$\Longrightarrow D=D'$。

3.计算下列数字行列式。

(1).$\begin{vmatrix}-4&5&3&2\\1&-2&-3&-4\\2&3&5&7\\-3&6&3&4\end{vmatrix}$

>$$\begin{aligned}\begin{vmatrix}-4&5&3&2\\1&-2&-3&-4\\2&3&5&7\\-3&6&3&4\end{vmatrix}&=-\begin{vmatrix}1&-2&-3&-4\\-4&5&3&2\\2&3&5&7\\-3&6&3&4\end{vmatrix}\\&=-\begin{vmatrix}1&-2&-3&-4\\0&-3&-9&-14\\0&7&11&15\\0&0&-3&-4\end{vmatrix}\\&=3\begin{vmatrix}1&-2&-3&-4\\0&1&3&\dfrac{14}3\\0&0&-10&-\dfrac{53}3\\0&0&-3&-4\end{vmatrix}\\&=3\begin{vmatrix}1&-2&-3&-4\\0&1&3&\dfrac{14}3\\0&0&-10&-\dfrac{53}3\\0&0&0&\dfrac{13}{10}\end{vmatrix}=-39\end{aligned}$$

(2).$\begin{vmatrix}1&2&3&4\\2&3&4&1\\3&4&1&2\\4&1&2&3\end{vmatrix}$

>$$
>\begin{aligned}\begin{vmatrix}1&2&3&4\\2&3&4&1\\3&4&1&2\\4&1&2&3\end{vmatrix}&=\begin{vmatrix}1&2&3&4\\0&-1&-3&-6\\0&-2&-8&-10\\0&-7&-10&-13\end{vmatrix}\\&=-\begin{vmatrix}1&2&3&4\\0&1&3&6\\0&0&-2&2\\0&0&11&29\end{vmatrix}\\&=2\begin{vmatrix}1&2&3&4\\0&1&3&6\\0&0&1&-1\\0&0&0&40\end{vmatrix}=80\end{aligned}
>$$

4.计算下列行列式。

(1).$\begin{vmatrix}a&0&a&0&a\\b&0&c&0&d\\b^2&0&c^2&0&d^2\\0&ab&0&bc&0\\0&cd&0&da&0\end{vmatrix}$。

>$$\begin{aligned}\begin{vmatrix}a&0&a&0&a\\b&0&c&0&d\\b^2&0&c^2&0&d^2\\0&ab&0&bc&0\\0&cd&0&da&0\end{vmatrix}&=a\begin{vmatrix}1&0&1&0&1\\0&0&c-b&0&d-b\\0&0&c^2-b^2&0&d^2-b^2\\0&ab&0&bc&0\\0&cd&0&da&0\end{vmatrix}\\&=a\begin{vmatrix}1&0&1&0&1\\0&0&c-b&0&d-b\\0&0&0&0&(d-b)(c+b)\\0&ab&0&bc&0\\0&cd&0&da&0\end{vmatrix}\\&=a(c-b)(d-b)(c+b)(-a^2bd+c^2bd)=abd(d-b)(c^2-b^2)(c^2-a^2)\end{aligned}$$

(2).$\begin{vmatrix}a^2&(a+1)^2&(a+2)^2&(a+3)^2\\b^2&(b+1)^2&(b+2)^2&(b+3)^2\\c^2&(c+1)^2&(c+2)^2&(c+3)^2\\d^2&(d+1)^2&(d+2)^2&(d+3)^2\end{vmatrix}$。

>$$\begin{aligned}\begin{vmatrix}a^2&(a+1)^2&(a+2)^2&(a+3)^2\\b^2&(b+1)^2&(b+2)^2&(b+3)^2\\c^2&(c+1)^2&(c+2)^2&(c+3)^2\\d^2&(d+1)^2&(d+2)^2&(d+3)^2\end{vmatrix}\xrightarrow{c_1-3c_2+3c_3-c_4}\begin{vmatrix}0&(a+1)^2&(a+2)^2&(a+3)^2\\0&(b+1)^2&(b+2)^2&(b+3)^2\\0&(c+1)^2&(c+2)^2&(c+3)^2\\0&(d+1)^2&(d+2)^2&(d+3)^2\end{vmatrix}\end{aligned}=0$$

5.令 $f(\lambda)=\begin{vmatrix}\lambda-1&1&-1\\-2&\lambda+2&-2\\1&-1&\lambda-1\end{vmatrix}$，求 $\lambda^2$ 前面的系数。

>注意到当 $i=j$ 时，$a_{i,j}$ 含有 $\lambda$ 项。
>
>而此时 $\lambda$ 的次数至少为 $3$。
>
>因此 $\lambda^2$ 前面的系数为 $0$。

6.求方程 $\begin{vmatrix}\lambda&-1&-1&1\\-1&\lambda&1&-1\\-1&1&\lambda&-1\\1&-1&-1&\lambda\end{vmatrix}=0$ 的解。

>$\begin{aligned}\begin{vmatrix}\lambda&-1&-1&1\\-1&\lambda&1&-1\\-1&1&\lambda&-1\\1&-1&-1&\lambda\end{vmatrix}&=\begin{vmatrix}0&\lambda-1&\lambda-1&-\lambda^2+1\\0&\lambda-1&0&\lambda-1\\0&0&\lambda-1&\lambda-1\\1&-1&-1&\lambda\end{vmatrix}\\&=(\lambda-1)^3\begin{vmatrix}0&1&1&-1-\lambda\\0&1&0&1\\0&0&1&1\\1&-1&-1&\lambda\end{vmatrix}\\&=(\lambda-1)^3\begin{vmatrix}0&0&1&-\lambda-2\\0&1&0&1\\0&0&1&1\\1&-1&-1&\lambda\end{vmatrix}\\&=(\lambda-1)^3\begin{vmatrix}0&0&0&-\lambda-3\\0&1&0&1\\0&0&1&1\\1&-1&-1&\lambda\end{vmatrix}=(\lambda-1)^3(\lambda+3)\end{aligned}$。
>
>$(\lambda-1)^3(\lambda+3)=0$，$\lambda=1$ 或 $-3$。

7.计算下列 $n(n\ge3)$ 阶箭形行列式，其中 $a\not=0,\prod\limits_{i=1}^na_i\not=0$。

(1).$\begin{vmatrix}2&1&1&\cdots&1\\1&2&1&\cdots&1\\1&1&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&1\\1&1&\cdots&1&2\end{vmatrix}$。

>$\begin{aligned}\begin{vmatrix}2&1&1&\cdots&1\\1&2&1&\cdots&1\\1&1&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&1\\1&1&\cdots&1&2\end{vmatrix}&=\begin{vmatrix}2&1&1&\cdots&1\\-1&1&0&\cdots&0\\-1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\-1&0&\cdots&0&1\end{vmatrix}\end{aligned}$。
>
>将 $\begin{vmatrix}2&1&1&\cdots&1\\-1&1&0&\cdots&0\\-1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\-1&0&\cdots&0&1\end{vmatrix}$ 按第一行展开，$\begin{vmatrix}2&1&1&\cdots&1\\-1&1&0&\cdots&0\\-1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\-1&0&\cdots&0&1\end{vmatrix}=2+1+1+\cdots+1=2+(n-1)=n+1$。

(2).$\begin{vmatrix}a_0&1&1&\cdots&1\\1&a_1&0&\cdots&0\\1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\1&0&\cdots&0&a_{n-1}\end{vmatrix}$

>将 $\begin{vmatrix}a_0&1&1&\cdots&1\\1&a_1&0&\cdots&0\\1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\1&0&\cdots&0&a_{n-1}\end{vmatrix}$ 按第一行展开，$\begin{vmatrix}a_0&1&1&\cdots&1\\1&a_1&0&\cdots&0\\1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\1&0&\cdots&0&a_{n-1}\end{vmatrix}=\prod\limits_{i=0}^{n-1}a_i+\dfrac{\prod\limits_{i=1}^{n_1}a_i}{a_1}+\dfrac{\prod\limits_{i=1}^{n_1}a_i}{a_2}+\cdots+\dfrac{\prod\limits_{i=1}^{n_1}a_i}{a_{n-1}}=(\prod\limits_{i=1}^{n_1}a_i)(a_0+\sum\limits_{i=1}^{n-1}\dfrac1{a_i})$。

(3).$\begin{vmatrix}1+a&2&3&\cdots&n\\1&2+a&3&\cdots&n\\1&2&3+a&\cdots&n\\\vdots&\vdots&\vdots&\ddots&\vdots\\1&2&3&\cdots&n+a\end{vmatrix}$

>$\begin{vmatrix}1+a&2&3&\cdots&n\\1&2+a&3&\cdots&n\\1&2&3+a&\cdots&n\\\vdots&\vdots&\vdots&\ddots&\vdots\\1&2&3&\cdots&n+a\end{vmatrix}=\begin{vmatrix}1+a&2&3&\cdots&n\\-a&a&0&\cdots&0\\-a&0&a&\cdots&0\\\vdots&\vdots&\vdots&\ddots&\vdots\\-a&0&0&\cdots&a\end{vmatrix}$
>
>由第二问，$\begin{vmatrix}1+a&2&3&\cdots&n\\-a&a&0&\cdots&0\\-a&0&a&\cdots&0\\\vdots&\vdots&\vdots&\ddots&\vdots\\-a&0&0&\cdots&a\end{vmatrix}=a^{n-1}(1+a-a\cdot\dfrac{n-1}a)=a^{n-1}(a-n+2)$。

(4).$\begin{vmatrix}1+a_1&1&1&\cdots&1\\1&1+a_2&1&\cdots&1\\1&1&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&1\\1&1&\cdots&1&1+a_n\end{vmatrix}$

>$\begin{vmatrix}1+a_1&1&1&\cdots&1\\1&1+a_2&1&\cdots&1\\1&1&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&1\\1&1&\cdots&1&1+a_n\end{vmatrix}=\begin{vmatrix}1+a_1&1&1&\cdots&1\\-a_1&a_2&1&\cdots&0\\-a_1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\-a_1&0&\cdots&0&a_n\end{vmatrix}$。
>
>由第二问，$\begin{vmatrix}1+a_1&1&1&\cdots&1\\-a_1&a_2&1&\cdots&0\\-a_1&0&\ddots&\ddots&\vdots\\\vdots&\vdots&\ddots&\ddots&0\\-a_1&0&\cdots&0&a_n\end{vmatrix}=(\prod\limits_{i=2}^n a_i)(1+a_1-a_1\sum\limits_{i=2}^n\dfrac1{a_i})$。