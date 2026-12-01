# 第十一周作业（矩阵计算相关）

**1.** 设 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 是一组 $n$ 维向量，证明：向量组 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关的充要条件是

$$
D=\begin{vmatrix}
\alpha_1^T\alpha_1 & \alpha_1^T\alpha_2 & \cdots & \alpha_1^T\alpha_n\\
\alpha_2^T\alpha_1 & \alpha_2^T\alpha_2 & \cdots & \alpha_2^T\alpha_n\\
\vdots & \vdots & & \vdots\\
\alpha_n^T\alpha_1 & \alpha_n^T\alpha_2 & \cdots & \alpha_n^T\alpha_n
\end{vmatrix}\neq 0.
$$

>设 $A=\begin{bmatrix}\alpha_1&\alpha_2&\cdots&\alpha_n\end{bmatrix}$，则 $D=|A^TA|$.
>
>由于 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关，则 $|A|\neq0$.
>
>因此 $|A^TA|=|A|^2\neq0$.
>
>必要性；由于 $D\neq0$，则 $|A^TA|\neq0$，所以 $|A|\neq0$，因此 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关。

**2.** 设 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 是一组 $m$ 维（$m>n$）实向量，证明：向量组 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关的充要条件是

$$
D=\begin{vmatrix}
\alpha_1^T\alpha_1 & \alpha_1^T\alpha_2 & \cdots & \alpha_1^T\alpha_n\\
\alpha_2^T\alpha_1 & \alpha_2^T\alpha_2 & \cdots & \alpha_2^T\alpha_n\\
\vdots & \vdots & & \vdots\\
\alpha_n^T\alpha_1 & \alpha_n^T\alpha_2 & \cdots & \alpha_n^T\alpha_n
\end{vmatrix}\neq 0.
$$

并举例说明：如果 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 不是实向量，当 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关时未必有 $D=\det(\alpha_i^T\alpha_j)\neq 0$.

>设 $A=\begin{bmatrix}\alpha_1&\alpha_2&\cdots&\alpha_n\end{bmatrix}$，则 $D=|A^TA|$.
>
>充分性：由于 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关，则 $Ax=0$ 只有零解。
>
>因此 $A^TAx=0$ 也只有零解，所以 $|A^TA|\neq0$.
>
>必要性：因为 $D\neq0$，所以 $|A^TA|\neq0$，因此 $Ax=0$ 只有零解，所以 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关。
>
>举例：设 $\alpha_1=\begin{bmatrix}1\\i\end{bmatrix}$，$\alpha_2=\begin{bmatrix}i\\-1\end{bmatrix}$，则 $\alpha_1,\alpha_2$ 线性无关，但 $D=\det(\alpha_i^T\alpha_j)=0$.

**3.** 设 $A$ 为 $n$ 阶实方阵，它的每个元素都是 $a$，且 $a$ 为非零实数.

(1) 计算行列式 $|A+naI_n|$.

>$|A+naI_n|=(na)^n|I_n+\dfrac{1}{a}A|=(na)^n|I_n+\begin{bmatrix}1\\1\\\vdots\\1\end{bmatrix}\begin{bmatrix}1&1&\cdots&1\end{bmatrix}|=|I_1+\begin{bmatrix}1&1&\cdots&1\end{bmatrix}\begin{bmatrix}1\\1\\\vdots\\1\end{bmatrix}|=2(an)^n$.

(2) 证明 $n$ 阶方阵 $A+naI_n$ 可逆，并求 $(A+naI_n)^{-1}$.

>$|A+naI_n|=2(an)^n\neq0$，所以 $A+naI_n$ 可逆。
>
>注意到 $A^2=naA$，而 $(A+anI_n)(A-2anI_n)=A^2-anA-2(an)^2I_n=-2(an)^2I_n$，所以 $(A+anI_n)^{-1}=-\dfrac{1}{2(an)^2}(A-2anI_n)$.

**4.** 设 $A,B$ 均为 $n$（$n\ge2$）阶方阵，且 $AB=BA$，$A$ 可逆. 证明：

$$
\begin{vmatrix}
A & B\\
B & A
\end{vmatrix}=|A^2-B^2|.
$$

举例并验证：当 $AB=BA$ 不成立时，未必有

$$
\begin{vmatrix}
A & B\\
B & A
\end{vmatrix}=|A^2-B^2|.
$$

>$\begin{bmatrix}I_n&O\\-I_n&I_n\end{bmatrix}\begin{bmatrix}I_n&O\\O&A\end{bmatrix}\begin{bmatrix}B&O\\O&I_n\end{bmatrix}\begin{bmatrix}A&B\\B&A\end{bmatrix}=\begin{bmatrix}BA&B^2\\AB-BA&A^2-B^2\end{bmatrix}$.
>
>由于 $AB=BA$，则 $|A||B|\begin{vmatrix}A&B\\B&A\end{vmatrix}=|A||B||A^2-B^2|\Longrightarrow\begin{vmatrix}A&B\\B&A\end{vmatrix}=|A^2-B^2|$.
>
>举例：$A=\begin{bmatrix}1&0\\0&2\end{bmatrix}$，$B=\begin{bmatrix}0&1\\0&0\end{bmatrix}$，则 $AB\neq BA$，且 $\begin{vmatrix}A&B\\B&A\end{vmatrix}=|A^2-B^2|$ 不成立。

**5.** 设 $A_1,A_2,\cdots,A_s$（$s\ge2$）均为 $n$ 阶方阵.

(1) 利用分块矩阵乘法，证明：$r(A_1A_2)\ge r(A_1)+r(A_2)-n$.

>构造 $M=\begin{bmatrix}I_n&A_2\\O&A_1A_2\end{bmatrix}$.
>
>则 $\begin{bmatrix}I_n&O\\-A&I_n\end{bmatrix}\begin{bmatrix}I_n&A_2\\O&A_1A_2\end{bmatrix}=\begin{bmatrix}I_n&A_2\\-A_1&0\end{bmatrix}$.
>
>$\begin{bmatrix}I_n&A_2\\-A_1&O\end{bmatrix}\begin{bmatrix}I_n&-A_2\\O&I_n\end{bmatrix}=\begin{bmatrix}I_n&O\\-A_1&A_1A_2\end{bmatrix}=r(A_1A_2)+n$.
>
>又因为 $r(M)\ge r(A_1)+r(A_2)$，所以 $r(A_1A_2)\ge r(A_1)+r(A_2)-n$.

(2) 证明：如果 $A_1A_2\cdots A_s=O$，则 $r(A_1)+r(A_2)+\cdots+r(A_s)\le(s-1)n$.

>$0=r(A_1A_2\cdots A_s)\ge r(A_1)+r(A_2A_3\cdots A_s)-n\ge r(A_1)+r(A_2)+r(A_3\cdots A_s)-2n\ge\cdots\ge r(A_1)+r(A_2)+\cdots+r(A_s)-(s-1)n$.
>
>$\Longrightarrow r(A_1)+r(A_2)+\cdots+r(A_s)\le(s-1)n$.

**6.** 已知 $A,B$ 均为 $n$ 阶方阵，$M=\begin{bmatrix}A&A\\O&B\end{bmatrix}$.

(1) 证明：$r(M)=r(A)+r(B)$；

>$\begin{bmatrix}A&A\\O&B\end{bmatrix}\begin{bmatrix}I_n&-I_n\\O&I_n\end{bmatrix}=\begin{bmatrix}A&O\\O&B\end{bmatrix}$，所以 $r(M)=r(A)+r(B)$.

(2) 当 $A,B$ 可逆时，证明 $M$ 可逆，并求 $M^{-1}$.

>$|M|=|AB|=|A||B|$。而 $A,B$ 可逆，所以 $|M|\neq0$，因此 $M$ 可逆。
>
>$M^{-1}=\begin{bmatrix}I_n&-I_n\\O&I_n\end{bmatrix}\begin{bmatrix}A^{-1}&O\\O&B^{-1}\end{bmatrix}=\begin{bmatrix}I_n&I_n\\O&I_n\end{bmatrix}\begin{bmatrix}A^{-1}&O\\O&B^{-1}\end{bmatrix}=\begin{bmatrix}A^{-1}&-B^{-1}\\O&B^{-1}\end{bmatrix}$.

**7.** 设方阵 $H_1=\begin{bmatrix}0&1\\1&0\end{bmatrix}$，$H_{n+1}=\begin{bmatrix}H_n&I\\I&H_n\end{bmatrix}$，其中 $I$ 是和 $H_n$ 同阶的单位阵，求 $r(H_4)$.

>$|H_3|=|H_2^2-I|=|H_1^2-I|^2=|-I|^2=1$，所以 $r(H_3)=8$.
>
>因此 $H_3$ 可逆。
>
>$H_4=\begin{bmatrix}H_3&I\\I&H_3\end{bmatrix}$.
>
>$\begin{bmatrix}I&-H_3\\O&I\end{bmatrix}\begin{bmatrix}H_3&I\\I&H_3\end{bmatrix}\begin{bmatrix}I&O\\-H_3^{-1}&I\end{bmatrix}=\begin{bmatrix}H_3-H_3^{-1}&O\\O&H_3\end{bmatrix}$.
>
>则 $r(H_4)=r(H_3-H_3^{-1})+r(H_3)=r(H_3-H_3^{-1})+8$.
>
>$H_3^{-1}=\begin{bmatrix}H_2^{-1}&-H_2^{-1}\\-H_2^{-1}&H_2^{-1}\end{bmatrix}$，所以 $H_3-H_3^{-1}=\begin{bmatrix}H_2-H_2^{-1}&I+H_2^{-1}\\I+H_2^{-1}&H_2-H_2^{-1}\end{bmatrix}$.
>
>又 $\begin{bmatrix}I&-(I+H_2^{-1})\\O&I\end{bmatrix}\begin{bmatrix}H_2-H_2^{-1}&I+H_2^{-1}\\I+H_2^{-1}&H_2-H_2^{-1}\end{bmatrix}\begin{bmatrix}I&O\\-(I+H_2^{-1})&I\end{bmatrix}=\begin{bmatrix}H_2-H_2^{-1}-(I+H_2^{-1})^2&O\\O&H_2-H_2^{-1}\end{bmatrix}$.
>
>而 $H_2-H_2^{-1}-(I+H_2^{-1})^2=-2I$，所以 $r(H_3-H_3^{-1})=r(H_2-H_2^{-1}-(I+H_2^{-1})^2)+r(H_2-H_2^{-1})=2+4=6$.
>
>因此 $r(H_4)=r(H_3-H_3^{-1})+r(H_3)=6+8=14$.

**8.** 求下述矩阵的所有特征值和特征向量，其中

(1) $A=\begin{bmatrix}4&7&-3\\-2&-4&2\\-4&-10&4\end{bmatrix}$，

>$A-\lambda I_3=\begin{bmatrix}4-\lambda&7&-3\\-2&-4-\lambda&2\\-4&-10&4-\lambda\end{bmatrix}$.
>
>$|A-\lambda I_3|=-\lambda^3+4\lambda^2-6\lambda+8$.
>
>解得 $\lambda=2$.
>
>$(A-2I_3)\alpha=0\Longrightarrow\begin{bmatrix}2&7&-3\\-2&-6&2\\-4&-10&2\end{bmatrix}\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=0$.
>
>特征向量为 $\alpha_1=\begin{bmatrix}-2\\1\\1\end{bmatrix}$.

(2) $A=\begin{bmatrix}1&-1&0\\5&1&-2\\0&2&1\end{bmatrix}$，

>$A-\lambda I_3=\begin{bmatrix}1-\lambda&-1&0\\5&1-\lambda&-2\\0&2&1-\lambda\end{bmatrix}$.
>
>$|A-\lambda I_3|=-\lambda^3+3\lambda^2-12\lambda+10=-(\lambda-1)(\lambda^2-2\lambda+10)$.
>
>解得 $\lambda=1$.
>
>$(A-I_3)\alpha=0\Longrightarrow\begin{bmatrix}0&-1&0\\5&0&-2\\0&2&0\end{bmatrix}\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=0$.
>
>特征向量为 $\alpha_1=\begin{bmatrix}2\\0\\5\end{bmatrix}$.

(3) $A=\begin{bmatrix}1&3&1\\3&5&3\\1&3&1\end{bmatrix}$.

>$A-\lambda I_3=\begin{bmatrix}1-\lambda&3&1\\3&5-\lambda&3\\1&3&1-\lambda\end{bmatrix}$.
>
>$|A-\lambda I_3|=-\lambda^3+7\lambda^2-8\lambda=-(\lambda+1)(\lambda-8)\lambda$.
>
>解得 $\lambda=0,-1,8$.
>
>当 $\lambda=0$ 时，$(A-0I_3)\alpha=0\Longrightarrow\begin{bmatrix}1&3&1\\3&5&3\\1&3&1\end{bmatrix}\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=0$.
>
>特征向量为 $\alpha_1=\begin{bmatrix}-4\\3\\1\end{bmatrix}$.
>
>当 $\lambda=-1$ 时，$(A+I_3)\alpha=0\Longrightarrow\begin{bmatrix}2&3&1\\3&6&3\\1&3&2\end{bmatrix}\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=0$.
>
>特征向量为 $\alpha_2=\begin{bmatrix}-1\\1\\-1\end{bmatrix}$.
>
>当 $\lambda=8$ 时，$(A-8I_3)\alpha=0\Longrightarrow\begin{bmatrix}-7&3&1\\3&-3&3\\1&3&-7\end{bmatrix}\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=0$.
>
>特征向量为 $\alpha_3=\begin{bmatrix}1\\2\\1\end{bmatrix}$.

**9.** 给定向量 $x=(x_1,x_2,x_3)^T$，满足 $x_1^2+x_2^2+x_3^2\ge1$. 求矩阵

$$
A(x_1,x_2,x_3)=\begin{bmatrix}
x_2^2+x_3^2 & -x_1x_2 & -x_1x_3\\
-x_1x_2 & x_1^2+x_3^2 & -x_2x_3\\
-x_1x_3 & -x_2x_3 & x_1^2+x_2^2
\end{bmatrix}
$$

的所有特征值.
>$A=(-x_ix_j)_{3\times3}+(x_1^2+x_2^2+x_3^2)I_3$.
>
>$A-\lambda I_3=\begin{bmatrix}x_2^2+x_3^2-\lambda & -x_1x_2 & -x_1x_3\\-x_1x_2 & x_1^2+x_3^2-\lambda & -x_2x_3\\-x_1x_3 & -x_2x_3 & x_1^2+x_2^2-\lambda\end{bmatrix}=(x_1^2+x_2^2+x_3^2-\lambda)I_3-\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\begin{bmatrix}x_1&x_2&x_3\end{bmatrix}$.
>
>$|A-\lambda I_3|=(x_1^2+x_2^2+x_3^2-\lambda)-(x_1^2+x_2^2-x_3^2)=0$.
>
>$\Longrightarrow\lambda=0$.

**10.** 设 $A$ 为 3 阶矩阵，特征值分别是 $1,-1,2$，对应的特征向量分别是 $\alpha_1,\alpha_2,\alpha_3$，$B=A^2-2A+3I_3$，求 $B$ 的特征值与特征向量.

>$B\alpha_1=(A^2-2A+3I_3)\alpha_1=(1^2-2\cdot1+3)\alpha_1=2\alpha_1$.
>
>$B\alpha_2=(A^2-2A+3I_3)\alpha_2=(-1^2-2\cdot(-1)+3)\alpha_2=6\alpha_2$.
>
>$B\alpha_3=(A^2-2A+3I_3)\alpha_3=(2^2-2\cdot2+3)\alpha_3=3\alpha_3$.
>
>则 $B$ 的特征值为 $2,6,3$，对应的特征向量分别是 $\alpha_1,\alpha_2,\alpha_3$.
