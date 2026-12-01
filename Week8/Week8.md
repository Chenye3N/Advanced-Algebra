# 第八周作业（矩阵运算 + 矩阵的秩）

**1.** 举例说明下面命题是错误的.

(1) 若 $A^2=O$，则 $A=O$；

> 例如，取 $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$，则 $A^2=\begin{bmatrix}0&0\\0&0\end{bmatrix}=O$，但 $A\neq O$.

(2) 若 $A^2=A$，则 $A=O$ 或者 $A=I_n$；

> 例如，取 $A=\begin{bmatrix}1&0\\0&0\end{bmatrix}$，则 $A^2=A$，但 $A\neq O$ 且 $A\neq I_n$.

(3) 若 $AB=AC$，且 $A\neq O$，则 $B=C$.

>例如，取 $A=\begin{bmatrix}1&0\\0&0\end{bmatrix}$，$B=\begin{bmatrix}1&1\\0&0\end{bmatrix}$，$C=\begin{bmatrix}1&2\\0&0\end{bmatrix}$，则 $AB=AC=\begin{bmatrix}1&0\\0&0\end{bmatrix}$，但 $B\neq C$.

**2.** 求 $A^n$，其中 $A=\begin{bmatrix}1&-1&-1\\-1&1&-1\\-1&-1&1\end{bmatrix}$.

> 设 $J=\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}$，则 $A=2I_3-J$.
>
>$J^2=3J$，设 $A^n=p_nI_3+q_nJ$.
>
>则 $A^n=A^{n-1}(2I_3-J)=(2p_{n-1}I_3+q_{n-1}J)(2I_3-J)=4p_{n-1}I_3+2q_{n-1}J-2p_{n-1}J-q_{n-1}J^2=(4p_{n-1}-3q_{n-1})I_3+(2q_{n-1}-2p_{n-1})J$.
>
>因此 $\begin{cases}p_n=4p_{n-1}-3q_{n-1}\\q_n=2q_{n-1}-2p_{n-1}\end{cases}$，$p_1=2$，$q_1=-1$.
>
>解得 $\begin{cases}p_n=\dfrac{2^n+2^{n+1}}{3}\\q_n=-\dfrac{2^n-(-1)^n}{3}\end{cases}$
>
>因此 $$A^n=\dfrac{2^n+2^{n+1}}{3}I_3-\dfrac{2^n-(-1)^n}{3}J=\begin{bmatrix}\dfrac{2^{n+1}+(-1)^n}{3}&-\dfrac{2^n-(-1)^n}{3}&-\dfrac{2^n-(-1)^n}{3}\\-\dfrac{2^n-(-1)^n}{3}&\dfrac{2^{n+1}+(-1)^n}{3}&-\dfrac{2^n-(-1)^n}{3}\\-\dfrac{2^n-(-1)^n}{3}&-\dfrac{2^n-(-1)^n}{3}&\dfrac{2^{n+1}+(-1)^n}{3}\end{bmatrix}$$.

**3.** 设 $J=\begin{bmatrix}0&1&&\\&\ddots&\ddots&\\&&\ddots&1\\&&&0\end{bmatrix}$，求 $J^k$ 以及 $(aI_n+J)^k$，其中 $a\in\mathbb{R}$ 为非零常数.

>当 $k<n$ 时，$J^k=(a_{i,j})_{n\times n}$，其中 $a_{i,j}=\begin{cases}1,&i+j=k+2\ and\ i<j\\0,&others.\end{cases}$
>
>当 $k\ge n$ 时，$J^k=\mathbf{O_n}$.
>
>当 $k<n$ 时，$(aI_n+J)^k=\sum\limits_{i=0}^k\dbinom{i}{k}a^{k-i}J^i$.
>
>此时 $(aI_n+J)^k=(b_{ij})_{n\times n}$，其中 $b_{ij}=\begin{cases}\dbinom{i+j-2}{k}a^{i+j-2},&i+j\le k+2\ and\ i<j\\0,&ohters.\end{cases}$
>
>当 $k\ge n$ 时，此时 $(aI_n+J)^k=(b_{ij})_{n\times n}$，其中 $b_{i,j}=\begin{cases}0,&i\ge j\\\dbinom{i+j-2}{k}a^{i+j-2},& i<j\end{cases}$.

**4.** 定义 $f(\lambda)=a_n\lambda^n+a_{n-1}\lambda^{n-1}+\cdots+a_1\lambda+a_0$，$f(A)=a_nA^n+a_{n-1}A^{n-1}+\cdots+a_1A+a_0I_n$.

(1) $f(\lambda)=\lambda^2-6\lambda+9$，$A=\begin{bmatrix}2&1\\-1&4\end{bmatrix}$，求 $f(A)$.

>$A^2=\begin{bmatrix}3&6\\-6&15\end{bmatrix}$，$f(A)=A^2-6A+9I_2=\begin{bmatrix}3&6\\-6&15\end{bmatrix}-6\begin{bmatrix}2&1\\-1&4\end{bmatrix}+9\begin{bmatrix}1&0\\0&1\end{bmatrix}=\begin{bmatrix}-6&0\\0&0\end{bmatrix}$.

(2) $f(\lambda)=\lambda^3-6\lambda^2+11\lambda-6$，$A=\begin{bmatrix}-1&4&-2\\-3&4&0\\-3&1&3\end{bmatrix}$，求 $f(A)$.

>$f(A)=(A-I_3)(A-2I_3)(A-3I_3)=\begin{bmatrix}-2&4&-2\\-3&3&0\\-3&1&2\end{bmatrix}\begin{bmatrix}-3&4&-2\\-3&2&0\\-3&1&0\end{bmatrix}\begin{bmatrix}-4&4&-2\\-3&1&0\\-3&0&0\end{bmatrix}=\begin{bmatrix}0&-2&4\\0&-6&6\\0&-8&6\end{bmatrix}\begin{bmatrix}-4&4&-2\\-3&1&0\\-3&0&0\end{bmatrix}=\begin{bmatrix}-6&-2&0\\0&-6&0\\6&-8&0\end{bmatrix}$.

(3) 求 $|A-\lambda I|$，其中 $\lambda$ 是多项式 $f(\lambda)$ 的根，$A$ 和 $f(\lambda)$ 取 (1) 和 (2) 中的 $A$ 和 $f(\lambda)$.

>$f(\lambda)=0$，则 $\lambda=1$ 或 $\lambda=2$ 或 $\lambda=3$.
>
>当 $\lambda=1$ 时，$|A-I_2|=\begin{vmatrix}1&1\\-1&3\end{vmatrix}=4$.
>
>当 $\lambda=2$ 时，$|A-2I_2|=\begin{vmatrix}0&1\\-1&2\end{vmatrix}=1$.
>
>当 $\lambda=3$ 时，$|A-3I_2|=\begin{vmatrix}-1&1\\-1&1\end{vmatrix}=0$.

**5.** 证明：任意 $n$ 阶方阵可以写成一个对称矩阵与一个反对称矩阵之和.

>对于矩阵 $A=(a_{ij})_{n\times n}$，令 $B=\dfrac{A+A^T}{2}$，$C=\dfrac{A-A^T}{2}$，则 $B$ 为对称矩阵，$C$ 为反对称矩阵，且 $A=B+C$.

**6.** 已知 $\begin{bmatrix}1&1&-1\\0&2&2\\1&-1&0\end{bmatrix}X=\begin{bmatrix}-1&-3&1\\4&6&5\\-2&0&3\end{bmatrix}$，求 $X$.

>设 $A=\begin{bmatrix}1&1&-1\\0&2&2\\1&-1&0\end{bmatrix}$，$B=\begin{bmatrix}-1&-3&1\\4&6&5\\-2&0&3\end{bmatrix}$，则 $AX=B$.
>
>由于 $\det(A)\neq0$，则 $X=A^{-1}B$.
>
>$$\begin{aligned}
>[A|B]=\begin{bmatrix}1&1&-1&-1&-3&1\\0&2&2&4&6&5\\1&-1&0&-2&0&3\end{bmatrix}&\xrightarrow{r_3-r_1}\begin{bmatrix}1&1&-1&-1&-3&1\\0&2&2&4&6&5\\0&-2&1&-1&3&2\end{bmatrix}\\&\xrightarrow{r_3+r_2}\begin{bmatrix}1&1&-1&-1&-3&1\\0&2&2&4&6&5\\0&0&3&3&9&7\end{bmatrix}\\&\xrightarrow{\frac13r_3}\begin{bmatrix}1&1&-1&-1&-3&1\\0&2&2&4&6&5\\0&0&1&1&3&\frac73\end{bmatrix}\\&\xrightarrow{r_2-2r_3}\begin{bmatrix}1&1&-1&-1&-3&1\\0&2&0&2&0&\frac13\\0&0&1&1&3&\frac73\end{bmatrix}\\&\xrightarrow{\frac12r_2}\begin{bmatrix}1&1&-1&-1&-3&1\\0&1&0&1&0&\frac16\\0&0&1&1&3&\frac73\end{bmatrix}\\&\xrightarrow{r_1-r_2+r_3}\begin{bmatrix}1&0&0&-1&0&\frac{19}{6}\\0&1&0&1&0&\frac16\\0&0&1&1&3&\frac73\end{bmatrix}
>\end{aligned}$$
>
>因此 $X=\begin{bmatrix}\frac{19}{6}&\frac{1}{6}&\frac{7}{3}\\-1&1&1\\0&0&3\end{bmatrix}$.

**7.** 已知 $X\begin{bmatrix}1&1&1\\0&2&1\\2&4&3\end{bmatrix}=\begin{bmatrix}-1&-3&-2\\4&6&5\\2&0&1\end{bmatrix}$，求 $X$.

>设 $X=\begin{bmatrix}x_1&x_2&x_3\\x_4&x_5&x_6\\x_7&x_8&x_9\end{bmatrix}$.
>
>可以得到：
>$$\begin{cases}
>x_1+2x_3=-1\\
>x_1+2x_2+4x_3=-3\\
>x_1+x_2+3x_3=-2\\
>x_4+2x_6=4\\
>x_4+2x_5+4x_6=6\\
>x_4+x_5+3x_6=5\\
>x_7+2x_9=2\\
>x_7+2x_8+4x_9=0\\
>x_7+x_8+3x_9=1
>\end{cases}$$
>解得：
>$$\begin{cases}
>x_1=-1-2u\\
>x_2=-1-u\\
>x_3=u\\
>x_4=4-2v\\
>x_5=1-v\\
>x_6=v\\
>x_7=2-2w\\
>x_8=-1-w\\
>x_9=w
>\end{cases}$$
因此 $X=\begin{bmatrix}-1-2u&-1-u&u\\4-2v&1-v&v\\2-2w&-1-w&w\end{bmatrix}$，其中 $u,v,w\in \mathbb R$.

**8.** 解矩阵方程 $\begin{bmatrix}1&1&-1\\1&0&2\\2&1&-1\end{bmatrix}X\begin{bmatrix}2&1&0\\0&1&-1\\1&0&1\end{bmatrix}=\begin{bmatrix}1&2&0\\1&-1&2\\-1&1&0\end{bmatrix}$.

>设 $A=\begin{bmatrix}1&1&-1\\1&0&2\\2&1&-1\end{bmatrix}$，$B=\begin{bmatrix}2&1&0\\0&1&-1\\1&0&1\end{bmatrix}$，$C=\begin{bmatrix}1&2&0\\1&-1&2\\-1&1&0\end{bmatrix}$，则 $AXB=C$.
>
>由于 $\det(A)\neq0$ 且 $\det(B)\neq0$，则 $X=A^{-1}CB^{-1}$.
>
>$$\begin{aligned}
>[A|I_3]=\begin{bmatrix}1&1&-1&1&0&0\\1&0&2&0&1&0\\2&1&-1&0&0&1\end{bmatrix}&\xrightarrow{r_2-r_1}\begin{bmatrix}1&1&-1&1&0&0\\0&-1&3&-1&1&0\\2&1&-1&0&0&1\end{bmatrix}\\&\xrightarrow{r_3-2r_1}\begin{bmatrix}1&1&-1&1&0&0\\0&-1&3&-1&1&0\\0&-1&1&-2&0&1\end{bmatrix}\\&\xrightarrow{r_3-r_2}\begin{bmatrix}1&1&-1&1&0&0\\0&-1&3&-1&1&0\\0&0&-2&-1&-1&1\end{bmatrix}\\&\xrightarrow{-\frac12r_3}\begin{bmatrix}1&1&-1&1&0&0\\0&-1&3&-1&1&0\\0&0&1&\frac12&\frac12&-\frac12\end{bmatrix}\\&\xrightarrow{r_2-3r_3}\begin{bmatrix}1&1&-1&1&0&0\\0&-1&0&-\frac52&-\frac12&\frac32\\0&0&1&\frac12&\frac12&-\frac12\end{bmatrix}\\&\xrightarrow{-r_2}\begin{bmatrix}1&1&-1&1&0&0\\0&1&0&\frac52&\frac12&-\frac32\\0&0&1&\frac12&\frac12&-\frac12\end{bmatrix}\\&\xrightarrow{r_1+r_2+r_3}\begin{bmatrix}1&0&0&4&1&-2\\0&1&0&\frac52&\frac12&-\frac32\\0&0&1&\frac12&\frac12&-\frac12\end{bmatrix}
>\end{aligned}$$
>
>则 $A^{-1}=\begin{bmatrix}4&1&-2\\\frac52&\frac12&-\frac32\\\frac12&\frac12&-\frac12\end{bmatrix}$.
>
>$$\begin{aligned}
>[B|I_3]=\begin{bmatrix}2&1&0&1&0&0\\0&1&-1&0&1&0\\1&0&1&0&0&1\end{bmatrix}&\xrightarrow{r_3-\frac12r_1}\begin{bmatrix}2&1&0&1&0&0\\0&1&-1&0&1&0\\0&-\frac12&1&-\frac12&0&1\end{bmatrix}\\&\xrightarrow{r_3+\frac12r_2}\begin{bmatrix}2&1&0&1&0&0\\0&1&-1&0&1&0\\0&0&\frac12&-\frac12&\frac12&1\end{bmatrix}\\&\xrightarrow{2r_3}\begin{bmatrix}2&1&0&1&0&0\\0&1&-1&0&1&0\\0&0&1&-1&1&2\end{bmatrix}\\&\xrightarrow{r_2+r_3}\begin{bmatrix}2&1&0&1&0&0\\0&1&0&-1&2&2\\0&0&1&-1&1&2\end{bmatrix}\\&\xrightarrow{r_1-\frac12r_2-\frac12r_3}\begin{bmatrix}1&0&0&\frac12&-1&-1\\0&1&0&-1&2&2\\0&0&1&-1&1&2\end{bmatrix}\end{aligned}$$
>
>则 $B^{-1}=\begin{bmatrix}\frac12&-1&-1\\-1&2&2\\-1&1&2\end{bmatrix}$.
>
>则 $X=A^{-1}CB^{-1}=\begin{bmatrix}4&1&-2\\\frac52&\frac12&-\frac32\\\frac12&\frac12&-\frac12\end{bmatrix}\begin{bmatrix}1&2&0\\1&-1&2\\-1&1&0\end{bmatrix}\begin{bmatrix}\frac12&-1&-1\\-1&2&2\\-1&1&2\end{bmatrix}=\begin{bmatrix}-3&6&6\\-\frac{11}{2}&\frac{19}{2}&\frac{19}{2}\\-\frac{5}{2}&\frac{9}{2}&\frac{9}{2}\end{bmatrix}$.


**9.** 假设 $n$ 阶方阵 $A$ 和 $B$ 满足 $AB-BA=A$，证明：$\operatorname{tr}(A)=\operatorname{tr}(AB)=0$.

>$\operatorname{tr}(A)=\operatorname{tr}(AB-BA)=\operatorname{tr}(AB)-\operatorname{tr}(BA)=0$.
>
>$AB=AB^2-BAB$，$\operatorname{tr}(AB)=\operatorname{tr}(AB^2)-\operatorname{tr}(B(AB))=\operatorname{tr}(AB^2)-\operatorname{tr}(AB^2)=0$.

**10.** 设 $A$ 是 $m\times n$ 矩阵，$B$ 是 $n\times m$ 矩阵，证明：$\operatorname{tr}((AB)^k)=\operatorname{tr}((BA)^k)$，$k=1,2,3,\cdots$.

>$(AB)^k=A(BA)^{k-1}B$，$\operatorname{tr}((AB)^k)=\operatorname{tr}(A(BA)^{k-1}B)=\operatorname{tr}((BA)^{k-1}BA)=\operatorname{tr}((BA)^k)$.

**11.** 设 $A$ 和 $B$ 为 $n$ 阶实对称矩阵，$C$ 为 $n$ 阶实反对称矩阵，并且 $A^2+B^2=C^2$. 证明：$A=B=C$.（**提示**：证明 $\operatorname{tr}(A^TA)=\operatorname{tr}(B^TB)=\operatorname{tr}(C^TC)=0$）

>$\operatorname{tr}(C^2)=-\operatorname{tr}(C^TC)$.
>
>$\operatorname{tr}(A^2+B^2)=\operatorname{tr}(A^TA)+\operatorname{tr}(B^TB)$，则 $\operatorname{tr}(A^TA)+\operatorname{tr}(B^TB)=-\operatorname{tr}(C^TC)$，即 $\operatorname{tr}(A^TA)+\operatorname{tr}(B^TB)+\operatorname{tr}(C^TC)=0$.
>
>又因为 $\operatorname{tr}(A^TA)\ge0$，$\operatorname{tr}(B^TB)\ge0$，$\operatorname{tr}(C^TC)\ge0$，所以 $\operatorname{tr}(A^TA)=\operatorname{tr}(B^TB)=\operatorname{tr}(C^TC)=0$，即 $A=B=C=O$.

**12.** 设 $A$ 为 $n$ 阶方阵，证明：$r(A)=1\Longleftrightarrow A=\alpha\beta^T$，其中 $\alpha,\beta$ 为 $n$ 维非零列向量.

>必要性：当 $A=\alpha\beta^T$ 时，设 $\alpha=(\alpha_1,\alpha_2,\cdots,\alpha_n)^T$，$\beta=(\beta_1,\beta_2,\cdots,\beta_n)^T$，则 $A=\begin{bmatrix}\alpha_1\beta_1&\alpha_1\beta_2&\cdots&\alpha_1\beta_n\\\alpha_2\beta_1&\alpha_2\beta_2&\cdots&\alpha_2\beta_n\\\vdots&\vdots&\ddots&\vdots\\\alpha_n\beta_1&\alpha_n\beta_2&\cdots&\alpha_n\beta_n\end{bmatrix}$.
>
>对 $A$ 的任意两行 $i$ 行和 $j$ 行，$i\neq j$，有 $\dfrac{a_{ik}}{a_{jk}}=\dfrac{\alpha_i\beta_k}{\alpha_j\beta_k}=\dfrac{\alpha_i}{\alpha_j}$，$k=1,2,\cdots,n$，因此 $A$ 的任意两行线性相关，所以 $r(A)=1$.
>
>充分w性：当 $r(A)=1$ 时，$A$ 的任意两行线性相关，因此 $A$ 的所有行向量都可以表示为第一行向量的倍数，即 $A=\begin{bmatrix}a_{11}&a_{12}&\cdots&a_{1n}\\k_2a_{11}&k_2a_{12}&\cdots&k_2a_{1n}\\\vdots&\vdots&\ddots&\vdots\\k_na_{11}&k_na_{12}&\cdots&k_na_{1n}\end{bmatrix}$，其中 $k_i$ 为常数，$i=2,3,\cdots,n$.
>
>取 $\alpha=\begin{bmatrix}1\\k_2\\\vdots\\k_n\end{bmatrix}$，$\beta=\begin{bmatrix}a_{11}\\a_{12}\\\vdots\\a_{1n}\end{bmatrix}$，则 $A=\alpha\beta^T$.

**13.** 设 $A=(a_{ij})_{m\times n}$ 为实矩阵，证明：

(1) 在实数范围内，$Ax=0$ 与 $A^TAx=0$ 同解.

>对于 $Ax=0$ 的所有解，有 $A^TAx=A^T(Ax)=0$.
>
>因此 $Ax=0$ 的解集是 $A^TAx=0$ 的解集的子集.
>
>对于 $A^TAx=0$ 的所有解，有 $x^TA^TAx=(Ax)^T(Ax)=\|Ax\|^2=0$，因此 $Ax=0$.
>
>因此 $A^TAx=0$ 的解集是 $Ax=0$ 的解集的子集.
>
>因此 $Ax=0$ 与 $A^TAx=0$ 同解.

(2) $r(A)=r(A^TA)=r(A^T)=r(AA^T)$.

>$r(A)=A$ 的行秩 $=A^T$ 的列秩 $=r(A^T)$.
>
>又由于 $Ax=0$ 与 $A^TAx=0$ 同解，
>
>因此 $r(A)=r(A^TA)$.
>
>因此 $r(AA^T)=r(A^T)=r(A)=r(A^TA)$.

(3) 任给 $\beta\in\mathbb{R}^m$，$A^TAx=A^T\beta$ 一定有解.

>根据矩阵乘法的定义，$A^T\beta$ 必为 $A^T$ 各列的线性组合。
>
>又因为 $r(A^TA)=r(A^T)$，因此 $A^T\beta$ 在 $A^TA$ 空间内。
>
>因此必然存在 $x$，使得 $A^TAx=A^T\beta$.

**14.** 设 $A$ 为 $n\times m$ 矩阵，$B$ 为 $m\times n$ 矩阵，且 $n<m$. 证明：若 $AB=I_n$，则 $B$ 的列向量组线性无关.

>$r(I_n)=n=r(AB)\le\min\{r(A),r(B)\}\le r(B)\le n$，因此 $r(B)=n$，即 $B$ 的列向量组线性无关。

**15.** $n$ 阶方阵 $A$ 至少有 $n^2-n+1$ 个元素为零，证明 $A$ 是降秩方阵.

>在 $A$ 中任意取 $n$ 个元素 $a_1,a_2,\cdots,a_n$，由于至少有 $n^2-n+1$ 个元素为零，则这 $n$ 个元素中至少有一个为 $0$，即 $\prod\limits_{i=1}^{n}a_i=0$，因此 $A$ 的任意 $n$ 阶主子式为零，因此 $\det(A)=0$，所以 $A$ 是降秩方阵。

**16.** 设 $\eta_0$ 是非齐次方程组 $Ax=\beta$ 的一个特解，$\xi_1,\xi_2,\cdots,\xi_t$ 是其导出组的基础解系，证明：

(1) $\eta_0,\xi_1,\cdots,\xi_t$ 线性无关；

>若 $\eta_0,\xi_1,\cdots,\xi_t$ 线性相关，则存在不全为零的常数 $k_0,k_1,\cdots,k_t$，使得 $k_0\eta_0+k_1\xi_1+\cdots+k_t\xi_t=0$，即 $k_0\eta_0=-k_1\xi_1-\cdots-k_t\xi_t$.
>
>又因为 $\eta_0$ 是非齐次方程组 $Ax=\beta$ 的一个特解，$\xi_1,\xi_2,\cdots,\xi_t$ 是其导出组的基础解系，因此 $A\eta_0=\beta$，$A\xi_i=0$，$i=1,2,\cdots,t$.
>
>因此 $A(k_0\eta_0)=-k_1A\xi_1-\cdots-k_tA\xi_t=0$，即 $k_0\beta=0$，由于 $\beta\neq0$，所以 $k_0=0$，从而 $-k_1\xi_1-\cdots-k_t\xi_t=0$，由于 $\xi_1,\xi_2,\cdots,\xi_t$ 线性无关，所以 $k_1=k_2=\cdots=k_t=0$，这与 $k_0,k_1,\cdots,k_t$ 不全为零矛盾，因此 $\eta_0,\xi_1,\cdots,\xi_t$ 线性无关.

(2) 非齐次方程组的通解 $x$ 可以表示成

$$x=\lambda_0\eta_0+\lambda_1\eta_1+\cdots+\lambda_t\eta_t,$$

其中常数 $\lambda_0,\lambda_1,\cdots,\lambda_t$ 满足 $\lambda_0+\lambda_1+\cdots+\lambda_t=1$，$\eta_i=\eta_0+\xi_i$，$i=1,2,\cdots,t$.

>$x=(\lambda_0+\lambda_1+\cdots+\lambda_t)\eta_0+\lambda_1\xi_1+\cdots+\lambda_t\xi_t$.
>
>由于 $\lambda_0+\lambda_1+\cdots+\lambda_t=1$，则 $x=\eta_0+\lambda_1\xi_1+\cdots+\lambda_t\xi_t$，即 $x=\eta_0+\sum\limits_{i=1}^{t}\lambda_i\xi_i$，其中 $\lambda_i$ 为任意常数，$i=1,2,\cdots,t$.
>
>此时不难看出，此为 $x$ 的通解形式。

**17.** 设向量组 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 线性无关，$\beta_i=\sum\limits_{j=1}^{s}a_{ij}\alpha_j$，$i=1,2,\cdots,s$. 证明：$\beta_1,\beta_2,\cdots,\beta_s$ 线性无关的充要条件为 $D=\det(a_{ij})\neq 0$.

>令 $k_1\beta_1+k_2\beta_2+\cdots+k_s\beta_s=0$，
>
>则 $(k_1a_{11}+k_2a_{21}+\cdots+k_sa_{s1})\alpha_1+(k_1a_{12}+k_2a_{22}+\cdots+k_sa_{s2})\alpha_2+\cdots+(k_1a_{1s}+k_2a_{2s}+\cdots+k_sa_{ss})\alpha_s=0$.
>
>由于 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 线性无关，则有 $k_1a_{11}+k_2a_{21}+\cdots+k_sa_{s1}=0$，$k_1a_{12}+k_2a_{22}+\cdots+k_sa_{s2}=0$，$\cdots$，$k_1a_{1s}+k_2a_{2s}+\cdots+k_sa_{ss}=0$.
>
>即 $\forall i=1,2,\cdots,s$，有 $\sum\limits_{j=1}^{s}a_{ij}k_j=0$.
>
>令 $A=(a_{i,j})_{s\times s}$，则 $Ak=0$，其中 $k=(k_1,k_2,\cdots,k_s)^T$.
>
>充分性：若 $D=\det(a_{ij})\neq 0$，则 $A$ 可逆，$Ak=0$ 得 $k=0$，即 $\beta_1,\beta_2,\cdots,\beta_s$ 线性无关.
>
>必要性：若 $\beta_1,\beta_2,\cdots,\beta_s$ 线性无关，则 $Ak=0$ 得 $k=0$，即 $A$ 可逆，$D=\det(a_{ij})\neq 0$.

**18.** 给定 $n$ 阶方阵 $A$ 和 $B$，$[A,B]=AB-BA$ 称为矩阵 $A$ 和 $B$ 的交换子. 证明：

(1) 反对称性 $[A,B]=-[B,A]$.

>$[A,B]=AB-BA=-BA+AB=-[B,A]$.

(2) (双)线性性 任给 $k\in\mathbb{K}$，$A,B,C$ 均为 $n$ 阶方阵，则

$$[kA,B]=k[A,B],\quad [A+B,C]=[A,C]+[B,C],\quad [A,B+C]=[A,B]+[A,C].$$

>$[kA,B]=kAB-BkA=k(AB-BA)=k[A,B]$,
>
>$[A+B,C]=(A+B)C-C(A+B)=AC+BC-CA-CB=[A,C]+[B,C]$.
>
>$[A,B+C]=A(B+C)-(B+C)A=AB+AC-BA-CA=[A,B]+[A,C]$.

(3) $\operatorname{tr}([A,B])=0$.

>$\operatorname{tr}([A,B])=\operatorname{tr}(AB-BA)=\operatorname{tr}(AB)-\operatorname{tr}(BA)=0$.

(4) 若 $A$ 和 $B$ 均为实对称矩阵或实反对称矩阵，则 $[A,B]^T=-[A,B]$.

>$[A,B]^T=(AB)^T-(BA)^T=B^TA^T-A^TB^T=BA-AB=-[A,B]$.

(5) Jacobi 恒等式

$$[A,[B,C]]+[B,[C,A]]+[C,[A,B]]=0.$$

>$$\begin{aligned}
>[A,[B,C]]+[B,[C,A]]+[C,[A,B]]&=A(BC-CB)-(BC-CB)A+B(CA-AC)-(CA-AC)B+C(AB-BA)-(AB-BA)C\\&=ABC-ACB-BCA+CBA+BCA-BAC-CAB+ACB+CAB-CBA-ABC+BAC\\&=0.
>\end{aligned}$$
