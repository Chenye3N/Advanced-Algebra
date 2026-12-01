1. 利用范德蒙德行列式计算下列行列式的值：

$$
D_k=\begin{vmatrix}
1&1&\cdots&1\\
x_1&x_2&\cdots&x_n\\
x_1^2&x_2^2&\cdots&x_n^2\\
\vdots&\vdots&&\vdots\\
x_1^{k-1}&x_2^{k-1}&\cdots&x_n^{k-1}\\
x_1^{k+1}&x_2^{k+1}&\cdots&x_n^{k+1}\\
\vdots&\vdots&&\vdots\\
x_1^n&x_2^n&\cdots&x_n^n\\
\end{vmatrix},2\le k\le n-1
$$


>$V_n=\sum\limits_{j_1j_2\dots j_n}(-1)^{\tau(j_1j_2\dots j_n)}\prod\limits_{i=1}^{n}x_i^{j_i-1}$
>
>$D_k=\sum\limits_{j_1j_2\dots j_n}(-1)^{\tau(j_1j_2\dots j_n)}\prod\limits_{i=1}^{n}x_i^{j_i-o(j_i)}$，其中 $o(x)=\begin{cases}0,&x<k\\1,&x\ge k\end{cases}$。
>
>即在 $D_k$ 中，对于每一个排列，都有 $n-k$ 个数比 $V_n$ 中指数大 $1$。
>
>即：$D_k=(\sum\limits_{1\le j_1<j_2<\cdots<j_{n-k}\le n}(j_1j_2\cdots j_{n-k}))V_n$。
>
>$D_k=(\sum\limits_{1\le j_1<j_2<\cdots<j_{n-k}\le n}(j_1j_2\cdots j_{n-k}))\prod\limits_{1\le i<j\le n}(x_j-x_i)$。


2. 利用递推关系计算下述 $n(n\ge3)$ 阶三对角行列式。

(1).$D_n=\begin{vmatrix}1-a&a&&&\\-1&1-a&a&&\\&\ddots&\ddots&\ddots&\\&&-1&1-a&a\\&&&-1&1-a\end{vmatrix}$

>将行列式按第一行展开，得到
>
>$D_n=(1-a)\begin{vmatrix}1-a&a&&&\\-1&1-a&a&&\\&\ddots&\ddots&\ddots&\\&&-1&1-a&a\\&&&-a&1-a\end{vmatrix}-a\begin{vmatrix}-1&0&a&&\\&\ddots&\ddots&\ddots&\\&&-1&1-a&a\\&&&-a&1-a\end{vmatrix}=(1-a)D_{n-1}+aD_{n-2}$
>
>$x^2+(a-1)x-a=0$
>
>$x=-a$ 或 $x=1$。
>
>即 $D_n=A(-a)^n+B$。
>
>当 $n=1$ 时，$D_1=1-a$。
>
>当 $n=0$ 时，$D_0=1$。
>
>$\begin{cases}-aA+B=1-a\\A+B=1\end{cases}$
>
>解得：$\begin{cases}A=\dfrac{a}{a+1}\\\\B=\dfrac1{a+1}\end{cases}$
>
>即：$D_n=\dfrac{1-(-a)^{n+1}}{a+1}$。

(2).$\begin{vmatrix}\cos\alpha&1&&&\\1&2\cos\alpha&1&&\\&\ddots&\ddots&\ddots&\\&&1&2\cos\alpha&1\\&&&1&2\cos\alpha\end{vmatrix}$

>令 $D_n=\begin{vmatrix}2\cos\alpha&1&&&\\1&2\cos\alpha&1&&\\&\ddots&\ddots&\ddots&\\&&1&2\cos\alpha&1\\&&&1&2\cos\alpha\end{vmatrix}$，则 $D_n=2\cos\alpha D_{n-1}-D_{n-2}$。
>
>当 $\cos\alpha\not=\pm1$ 时，
>
>$D_n=2\cos\alpha D_{n-1}-D_{n-2}$ 的特征根为 $\cos\alpha\pm\sin\alpha i$。
>
>$D_n=C_1\cos{n\alpha}+C_2\sin{n\alpha}$。
>
>$D_0=1,D_1=2\cos\alpha$。
>
>解得：$\begin{cases}C_1=1\\C_2=\dfrac1{\tan\alpha}\end{cases}$。
>
>即：$D_n=\cos{n\alpha}+\dfrac1{\tan\alpha}\sin{n\alpha}$。
>
>$D=\cos\alpha D_{n-1}-D_{n-2}=\cos\alpha\cos{(n-1)\alpha}+\dfrac{\cos\alpha}{\tan\alpha}\sin{(n-1)\alpha}-\cos{(n-2)\alpha}-\dfrac1{\tan\alpha}\sin{(n-2)\alpha}$。
>
>当 $\cos\alpha=1$ 时，$D_n=2D_{n-1}-D_{n-2}$，$D_n=n+1$，$D=(n)-(n-1)=1$。
>
>当 $\cos\alpha=-1$ 时，$D_n=-2D_{n-1}-D_{n-2}$，$D_n=(-1)^n(n+1)$，$D=(-1)^n$。

(3).$D_n=\begin{vmatrix}a+b&ab&&&\\1&a+b&ab&&\\&\ddots&\ddots&\ddots&\\&&1&a+b&ab\\&&&1&a+b\end{vmatrix}$

>$D_n=(a+b)D_{n-1}-abD_{n-2}$。
>
>$x^2-(a+b)x+ab=0$，
>
>解得 $x=a$ 或 $x=b$。
>
>当 $a\not=b$ 时，
>
>设 $D_n=Aa^n+Bb^n$。
>
>$D_0=1,D_1=a+b$。
>
>解得：$\begin{cases}A=\dfrac{a}{a-b}\\\\B=\dfrac{b}{b-a}\end{cases}$。
>
>即：$D_n=\dfrac{a^{n+1}-b^{n+1}}{a-b}$。
>
>当 $a=b$ 时，$D_n=(C_1+C_2n)a^n$。
>
>解得：$\begin{cases}C_1=1\\C_2=1\end{cases}$
>
>$D_n=(n+1)a^n$。

(4).$D_n=\begin{vmatrix}a&b&&&\\c&a&b&&\\&\ddots&\ddots&\ddots&\\&&c&a&b\\&&&c&a\end{vmatrix}$

>$D_n=aD_{n-1}-bcD_{n-2}$。
>
>$D_0=1,D_1=a$。
>
>$x=\dfrac{a\pm\sqrt{a^2-4bc}}2$ 为其特征根。
>
>- $a^2=4bc$
>
>   $D_n=(C_1n+C_2)(\dfrac a2)^n$
>
>   解得：$\begin{cases}C_1=1\\C_2=1\end{cases}$
>
>   此时 $D_n=(n+1)(\dfrac a2)^n$。
>- $a^2\not=4bc$
>
>   $D_n=C_1(\dfrac{a+\sqrt{a^2-4bc}}2)^n+C_2(\dfrac{a-\sqrt{a^2-4bc}}2)^n$
>
>   解得：$\begin{cases}C_1=\dfrac{a+\sqrt{a^2-4bc}}{2\sqrt{a^2-4bc}}\\C_2=-\dfrac{a-\sqrt{a^2-4bc}}{2\sqrt{a^2-4bc}}\end{cases}$
>
>   $D_n=\dfrac{a+\sqrt{a^2-4bc}}{2\sqrt{a^2-4bc}}(\dfrac{a+\sqrt{a^2-4bc}}2)^n-\dfrac{a-\sqrt{a^2-4bc}}{2\sqrt{a^2-4bc}}(\dfrac{a-\sqrt{a^2-4bc}}2)^n$。

3. 求 $n(n\ge3)$ 阶行列式 $D=\det(a_{i,j})$，其中：

(1).$a_{i,j}=i+j$。

>$D\xrightarrow{r_3-r_1,r_2-r_1}\begin{vmatrix}2&3&\cdots&n+1\\1&1&\cdots&1\\2&2&\cdots&2\\\vdots&\vdots&\vdots&\vdots\end{vmatrix}=0$。

(2).$a_{i,j}=|i-j|$。

>$D\xrightarrow{r_i-r_{i+1},1\le i\le n-1}\begin{vmatrix}-1&1&1&\cdots&1\\-1&-1&1&\cdots&1\\-1&-1&-1&\cdots&1\\\vdots&\vdots&\vdots&&\vdots\\n-1&n-2&n-3&\cdots&0\end{vmatrix}\xrightarrow{x_i-x_{i+1},1\le i\le n-2}\begin{vmatrix}0&2&0&\cdots&0\\0&0&2&\cdots&0\\0&0&0&\cdots&0\\\vdots&\vdots&\vdots&&\vdots\\-1&-1&-1&\cdots&1\\n-1&n-2&n-3&\cdots&0\end{vmatrix}=2^{n-2}(-1)^{n-1}(n-1)$


(3).$a_{i,j}=\max\{i,j\}$。

>$D\xrightarrow{r_i-r_1,2\le i\le n}\begin{vmatrix}1&2&3&\cdots&n\\1&0&0&\cdots&0\\2&1&0&\cdots&0\\\vdots&\vdots&\vdots&&\vdots\\n-1&n-2&n-3&\cdots&0\end{vmatrix}=(-1)^{n-1}n$。

(4).$a_{i,j}=\delta_{i,j}-\dfrac{x_ix_j}{|\boldsymbol{x}|^2}$，$x_i$ 不全为 $0$，$|\boldsymbol x|^2=\sum\limits_{i=1}^nx_i^2$。

> $A=I+\dfrac{1}{|\boldsymbol{x}|^2}\begin{pmatrix}-x_1\\-x_2\\\vdots\\-x_n\end{pmatrix}\begin{pmatrix}x_1&x_2&\cdots&x_n\end{pmatrix}$
>
>$D=\det(A)=\det(I+\dfrac{1}{|\boldsymbol{x}|^2}\begin{pmatrix}-x_1\\-x_2\\\vdots\\-x_n\end{pmatrix}\begin{pmatrix}x_1&x_2&\cdots&x_n\end{pmatrix})=1+\dfrac{1}{|\boldsymbol{x}|^2}\begin{pmatrix}x_1&x_2&\cdots&x_n\end{pmatrix}\begin{pmatrix}-x_1\\-x_2\\\vdots\\-x_n\end{pmatrix}=0$。

4.计算下列 $n(n\ge3)$ 阶行列式。

(1).$\begin{vmatrix}3&2&2&\cdots&2\\-2&3&2&\cdots&2\\\vdots&\ddots&\ddots&\ddots&\vdots\\-2&\cdots&-2&3&2\\-2&\cdots&\cdots&-2&3\end{vmatrix}$

>$D_n\xrightarrow{r_i-r_{i+1}}\begin{vmatrix}5&-1&0&\cdots&0\\0&5&-1&\cdots&0\\\vdots&\ddots&\ddots&\ddots&\vdots\\0&\cdots&0&5&-1\\-2&\cdots&\cdots&-2&3\end{vmatrix}$
>
>将 $D_n$ 按第一行展开，得到 $D_n=5D_{n-1}-2$。
>
>$D_n-\dfrac12=5(D_{n-1}-\dfrac12)$。
>
>$D_1=3$，即 $D_n=\dfrac52\times5^{n-1}+\dfrac12$，即 $D_n=\dfrac{5^n+1}2$。

(2).$\begin{vmatrix}x&-1&0&\cdots&0\\0&x&-1&\cdots&0\\\vdots&\ddots&\ddots&\ddots&\vdots\\0&\cdots&0&x&-1\\a_n&a_{n-1}&\cdots&a_2&x+a_1\end{vmatrix}$

>将行列式按第一行展开，得到 $D_n=xD_{n-1}+a_n$。
>
>$D_2=x^2+a_1x+a_2$，$D_3=x^3+a_1x^2+a_2x+a_3$。
>
>猜测 $D_n=x^n+\sum\limits_{i=1}^na_ix^{n-i}$。
>
>下面用数学归纳法证明。
>
>若 $D_k=x^k+\sum\limits_{i=1}^ka_ix^{k-i}$，
>
>则 $D_{k+1}=xD_k+a_{k+1}$。
>
>$D_{k+1}=x^{k+1}+\sum\limits_{i=1}^{k+1}a_ix^{k+1-i}$。
>
>当 $n=2$ 时，$D_n$ 满足 $D_n=x^n+\sum\limits_{i=1}^na_ix^{n-i}$。
>
>故 $D_n=x^n+\sum\limits_{i=1}^na_ix^{n-i}$。

(3).$\begin{vmatrix}1&2&3&\cdots&n\\2&3&4&\cdots&1\\\vdots&\ddots&\ddots&\ddots&\vdots\\n-1&n&\cdots&n-3&n-2\\n&1&\cdots&n-2&n-1\end{vmatrix}$

>$D\xrightarrow{r_i-r_{i-1},2\le i\le n}\begin{vmatrix}1&2&3&\cdots&n\\1&1&1&\cdots&1-n\\\vdots&\ddots&\ddots&\ddots&\vdots\\1&\cdots&1&1&1\\1&1-n&\cdots&1&1\end{vmatrix}\xrightarrow{r_i-r_{i-1},3\le i\le n}\begin{vmatrix}1&2&3&\cdots&n\\1&1&1&\cdots&1-n\\0&\cdots&0&-n&n\\\vdots&\ddots&\ddots&\ddots&\vdots\\0&\cdots&-n&0&0\\0&-n&n&\cdots&0\end{vmatrix}$
>
>令 $M=\dfrac{(n-2)(n-3)}2$。
>
>
>当第一行取 $1$ 时，若第二行取 $i(i\not=n)$，此时排列为 $(1,i,n,n-1,n-2,\cdots,i+1,i-1,i-2,\cdots,2)$。
>
>此时值为 $(-1)^{M+n-i+i-2}n^{n-2}=(-1)^{M+n}n^{2n}$。
>
>当第一行取 $1$，第二行取 $n$ 时，此时排列为 $(1,n,n-1,n-2,\cdots,3,2)$。
>
>此时值为 $(-1)^{M+n-2+n-2}n^{n-2}(1-n)=(-1)^{M}n^{n-2}(1-n)$。
>
>当第一行取 $i(i\not=1)$，则第二行取 $1$，此时排列为 $(i,1,n,n-1,n-2,\cdots,i+1,i-1,\cdots,2)$。
>
>此时值为 $(-1)^{M+n-i+1+i-2}n^{n-2}i=(-1)^{M+n+1}n^{n-2}i$。
>
>将以上所有值加起来，得到 $D=n^{n-2}((-1)^{M+n}(n-1)+(-1)^M(1-n)-(-1)^{M+n}\times\dfrac{(n+2)(n-1)}{2})=\dfrac{(-1)^{\frac{n(n+1)}2}n^{n-1}(n-1）}2$。

(4).$\begin{vmatrix}1&1&1&\cdots&1\\1&\tbinom21&\tbinom31&\cdots&\tbinom n1\\\vdots&\ddots&\ddots&\ddots&\vdots\\1&\tbinom{n-1}{n-2}&\cdots&\tbinom{2n-4}{n-2}&\tbinom{2n-3}{n-2}\\1&\tbinom{n}{n-1}&\cdots&\tbinom{2n-3}{n-1}&\tbinom{2n-2}{n-1}\end{vmatrix}$

>由于$\binom{m}{k}-\binom{m-1}{k}=\binom{m-1}{k-1}$
>
>$D\xrightarrow{c_{i-1}-c_i}\begin{vmatrix}
>\binom{s}{0} & 0 & 0 & \cdots & 0\\
>\binom{s+1}{1} & \binom{s+1}{0} & \binom{s+2}{0} & \cdots & \binom{s+n-2}{0}\\
>\binom{s+2}{2} & \binom{s+2}{1} & \binom{s+3}{1} & \cdots & \binom{s+n-1}{1}\\
>\vdots & \vdots & \vdots & \ddots & \vdots\\
>\binom{s+n-1}{n-1} & \binom{s+n-1}{n-2} & \binom{s+n}{n-2} & \cdots & \binom{s+2n-3}{n-2}
>\end{vmatrix}\xrightarrow{c_i-c_{i-1}}\begin{vmatrix}
>\binom{s+1}{0} & 0 & \cdots & 0\\
>\binom{s+2}{1} & \binom{s+2}{0} & \cdots & \binom{s+n-2}{0}\\
>\vdots & \vdots & \ddots & \vdots\\
>\binom{s+n-1}{n-2} & \binom{s+n-1}{n-3} & \cdots & \binom{s+2n-4}{n-3}
\end{vmatrix}\xrightarrow{c_i-c_{i-1}}\cdots$
>
>最后的结果为一个主对角线均为 $1$ 的上三角行列式，故 $D=1$。

5. 证明：$\dfrac{\mathrm{d}}{\mathrm{d}t}\begin{vmatrix}a_{1,1}(t)&a_{1,2}(t)&\cdots&a_{1,n}(t)\\a_{2,1}(t)&a_{2,2}(t)&\cdots&a_{2,n}(t)\\\vdots&\vdots&&\vdots\\a_{n,1}(t)&a_{n,2}(t)&\cdots&a_{n,n}(t)\end{vmatrix}=\sum\limits_{j=1}^n\begin{vmatrix}a_{1,1}(t)&\cdots&\dfrac{\mathrm{d}}{\mathrm{d}t}a_{1,j}(t)&\cdots&a_{1,n}(t)\\a_{2,1}(t)&\cdots&\dfrac{\mathrm{d}}{\mathrm{d}t}a_{2,j}(t)&\cdots&a_{2,n}(t)\\\vdots&\vdots&\vdots&\vdots&\vdots\\a_{n,1}(t)&\cdots&\dfrac{\mathrm{d}}{\mathrm{d}t}a_{n,j}(t)&\cdots&a_{n,n}(t)\end{vmatrix}$。

>$$\begin{aligned}
>\dfrac{\mathrm{d}}{\mathrm{d}t}\begin{vmatrix}a_{1,1}(t)&a_{1,2}(t)&\cdots&a_{1,n}(t)\\a_{2,1}(t)&a_{2,2}(t)&\cdots&a_{2,n}(t)\\\vdots&\vdots&&\vdots\\a_{n,1}(t)&a_{n,2}(t)&\cdots&a_{n,n}(t)\end{vmatrix}&=\dfrac{\mathrm{d}}{\mathrm{d}t}\sum\limits_{j_1j_2\dots j_n}(-1)^{\tau(j_1j_2\dots j_n)}\prod\limits_{i=1}^n a_{i,j_i}(t)\\
>&=\sum\limits_{j_1j_2\dots j_n}(-1)^{\tau(j_1j_2\dots j_n)}\sum\limits_{k=1}^n\dfrac{\prod\limits_{v=1}^na_{i,j_i}(t)}{a_{k,j_k}(t)}\dfrac{\mathrm{d}}{\mathrm{d}t}a_{k,j_k}(t)\\
>&=\sum\limits_{j=1}^n\begin{vmatrix}a_{1,1}(t)&\cdots&\dfrac{\mathrm{d}}{\mathrm{d}t}a_{1,j}(t)&\cdots&a_{1,n}(t)\\a_{2,1}(t)&\cdots&\dfrac{\mathrm{d}}{\mathrm{d}t}a_{2,j}(t)&\cdots&a_{2,n}(t)\\\vdots&\vdots&\vdots&\vdots&\vdots\\a_{n,1}(t)&\cdots&\dfrac{\mathrm{d}}{\mathrm{d}t}a_{n,j}(t)&\cdots&a_{n,n}(t)\end{vmatrix}
>\end{aligned}$$

6. 如果齐次方程组 $\begin{cases}\lambda x_1+x_2+x_3=0\\x_1+\lambda x_2+x_3=0\\3x_1-x_2+\lambda x_3=0\end{cases}$ 有非零解，求 $\lambda$。

>$D=\begin{vmatrix}\lambda&1&1\\1&\lambda&1\\3&-1&\lambda\end{vmatrix}=\lambda^3+3-1-3\lambda-\lambda+\lambda=\lambda^3-3\lambda+2=0$。
>
>解得：$\lambda=1$ 或 $\lambda=-2$。

7. 求 $3$ 次多项式 $f(x)$，使得 $f(-1)=-5,f(1)=1,f(-2)=-23,f(2)=1$。

>$f(x)=\sum\limits_{i=0}^3 y_i\prod\limits_{j=0\ j\not=i}^n\dfrac{x-x_j}{x_i-x_j}$。
>
>代入数据，$f(x)=x^3-3x^2+2x+1$。

8.已知平面上三条不同的直线的方程分别为（$a,b,c$ 为常数）:
$$
ax+2by+3c=0,bx+2cy+3a=0,cx+2ay+3b=0
$$

证明这三条直线交于一点的充要条件为 $a+b+c=0$。

>直线 $l_1$ 与 直线 $l_2$ 的交点：$(\dfrac{3c^2-3ab}{b^2-ac},\dfrac{3a^2-3bc}{2b^2-2ac})$。
>
>直线 $l_1$ 与 直线 $l_3$ 的交点：$(\dfrac{3b^2-3ac}{a^2-bc},\dfrac{3c^2-3ab}{2a^2-2bc})$。
>充分性：当 $l_1,l_2,l_3$ 交于一点时，
>
>$\begin{cases}\dfrac{3c^2-3ab}{b^2-ac}=\dfrac{3b^2-3ac}{a^2-bc}\\\dfrac{3a^2-3bc}{2b^2-2ac}=\dfrac{3c^2-3ab}{2a^2-2bc}\end{cases}$
>
>化简得 $a^3+b^3+c^3=3abc$，即 $(a+b+c)(a^2+b^2+c^2-ab-bc-ca)=0$。
>
>因此 $a+b+c=0$ 或 $a^2+b^2+c^2-ab-bc-ca=0$。
>
>又因为 $a^2+b^2+c^2-ab-bc-ca=\dfrac12((a-b)^2+(b-c)^2+(c-a)^2)>0$，
>
>所以 $a+b+c=0$。
>
>必要性：因为 $a+b+c=0$，
>
>所以 $a^3+b^3+c^3=3abc$。
>
>所以 $\dfrac{3c^2-3ab}{b^2-ac}=\dfrac{3b^2-3ac}{a^2-bc},\dfrac{3a^2-3bc}{2b^2-2ac}=\dfrac{3c^2-3ab}{2a^2-2bc}$，即 $l_1,l_2,l_3$ 交于一点。