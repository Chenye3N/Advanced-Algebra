# 第十四周作业（2026，正定矩阵）

1. 教材第五章习题 7(3)(4)，8(2)，10，12，16。

>7. 判断下列二次型是否正定。
>
>    (3). $\sum\limits_{i=1}^nx_i^2+\sum\limits_{1\le i<j\le n}x_ix_j$.
>       >$A=\begin{bmatrix}1&\frac{1}{2}&\cdots&\frac{1}{2}\\\frac{1}{2}&1&\cdots&\frac{1}{2}\\\vdots&\vdots&\ddots&\vdots\\\frac{1}{2}&\frac{1}{2}&\cdots&1\end{bmatrix}$
>       >
>       >设 $D_n=|A|$.
>       >
>       >$D_n=\begin{bmatrix}1&\frac12&\frac12&\cdots&\frac12\\-\frac12&\frac12&0&\cdots&0\\-\frac12&0&\frac12&\cdots&0\\\vdots&\vdots&\vdots&\ddots&\vdots\\-\frac12&0&0&\cdots&\frac12\end{bmatrix}=\dfrac12D_{n-1}-\dfrac12\times(-1)^{n+1}\times(\dfrac12)^{n-1}\times(-1)^{n-2}=\dfrac12D_{n-1}+\dfrac1{2^n}$.
>       >
>       >$D_1=1>0$，因此 $D_n>0$.
>       >
>       >因此 $A$ 的所有主子式均大于零，所以 $f$ 正定。
>
>    (4). $\sum\limits_{i=1}^nx_i^2+\sum\limits_{i=1}^{n-1}x_ix_{i+1}$.
>       >$A=\begin{bmatrix}1&\frac12&\cdots&0\\\frac12&1&\cdots&0\\\vdots&\vdots&\ddots&\vdots\\0&0&\cdots&1\end{bmatrix}$.
>       >
>       >$D_n=|A|=D_{n-1}-\dfrac14 D_{n-2}$.
>       >
>       >解得 $D_n=\dfrac{n+1}{2^n}>0$.
>       >
>       >因此 $A$ 的所有主子式均大于零，所以 $f$ 正定。
>
>8. $t$ 取什么值时，下列二次型时正定的：
>
>    (2). $x_1^2+4x_2^2+x_3^2+2tx_1x_2+10x_1x_3+6x_2x_3$.
>       >$A=\begin{bmatrix}1&t&5\\t&4&3\\5&3&1\end{bmatrix}$.
>       >
>       >$\Delta_1=1>0$.
>       >
>       >$\Delta_2=4-t^2>0\Rightarrow -2<t<2$.
>       >
>       >$\Delta_3=|A|=-t^2+30t-105>0\Rightarrow 15-2\sqrt{30}<t<15+2\sqrt{30}$.
>       >
>       >因此，不存在 $t$ 使二次型正定。
>
>10. 设 $A$ 是实对称矩阵，证明：当实数 $t$ 充分大时，$A+tI_n$ 是正定矩阵。
>       >由于 $A$ 是实对称矩阵，则 $A$ 有 $n$ 个特征值 $\lambda_1,\lambda_2,\dots,\lambda_n$.
>       >
>       >则 $A+tI_n$ 的特征值为 $\lambda_1+t,\lambda_2+t,\dots,\lambda_n+t$.
>       >
>       >当 $t$ 充分大时，$\lambda_i+t>0$，因此 $A+tI_n$ 是正定矩阵。
>
>12. 设 $A$ 是 $n$ 阶实对称矩阵，且 $|A|<0$。证明：必存在 $n$ 维向量 $X\neq0$，使得 $X^TAX<0$.
>       >由于 $|A|<0$，则 $A$ 不是正定矩阵，也不是半正定矩阵。
>       >
>       >因此存在 $X$，使得 $X^TAX<0$.
>
>16. 设 $f(x_1,x_2,\dots,x_n)=X^TAX$ 是一实二次型。已知有 $n$ 维向量 $X_1,X_2$，使 $X_1^TAX_1>0,\quad X_2^TAX_2<0$。证明：必存在 $n$ 维向量 $X_0\neq0$，使得 $X_0^TAX_0=0$.
>       >设 $X=X_1+tX_2$.
>       >
>       >则 $X^TAX=(X_1+tX_2)^TA(X_1+tX_2)=X_1^TAX_1+(X_1^TAX_2+X_2^TAX_1)t+(X_2^TAX_2)t^2=(X_2^TAX_2)t^2+(2X_1^TAX_2)t+(X_1^TAX_1)$.
>       >
>       >设 $a=X_2^TX_2,b=2X_1^TAX_2,c=X_1^TAX_1$.
>       >
>       >则 $X^TAX=ax^2+bx+c$.
>       >
>       >其中 $a<0,c>0$.
>       >
>       >因此 $\Delta=b^2-4ac>0$.
>       >
>       >因此必定存在 $t$，使得 $X^TAX=0$.

2. 令 $f(x_1,\dots,x_n)=\sum_{i=1}^{n}x_i^2+3\sum_{1\le i<j\le n}x_ix_j$，判定 $f$ 是否正定。

>$A=\begin{bmatrix}1&\frac{3}{2}&\cdots&\frac{3}{2}\\\frac{3}{2}&1&\cdots&\frac{3}{2}\\\vdots&\vdots&\ddots&\vdots\\\frac{3}{2}&\frac{3}{2}&\cdots&1\end{bmatrix}$.
>
>则不难看出，$A$ 有特征值 $-\dfrac12$.
>
>由于 $-\dfrac12<0$，所以 $f$ 不是正定的。

3. 设 $A,B$ 均为实对称矩阵，**且 $A,B$ 中至少有一个为正定矩阵**，则 $AB$ 有 $n$ 个实特征值。

>由于 $A,B$ 中至少有一个为正定矩阵，不妨令 $A$ 为正定矩阵。
>
>则存在正定可逆矩阵 $D$，使得 $D^2=A$.
>
>令 $C=DBD$，则 $C$ 为实对称矩阵。
>
>由于 $D^{-1}ABD=D^{-1}ADD^{-1}BD=DBD=C$，因此 $AB\sim C$.
>
>由于 $C$ 为实对称矩阵，因此 $C$ 有 $n$ 个实特征值。
>
>又因为 $AB\sim C$，所以 $AB$ 也有 $n$ 个实特征值。

4. 设 $A$ 和 $B$ 正定，证明：$AB$ 的特征值均大于零。并举例说明未必有 $AB$ 正定。

>由于 $A$ 和 $B$ 正定，所以 $A$ 和 $B$ 的所有特征值均大于零。
>
>存在 $D$，使得 $D^2=A$.
>
>则 $DBD=(DBD)^T$.因此 $C=DBD$ 为实对称矩阵。
>
>$D^{-1}ABD=D^{-1}ADD^{-1}BD=DBD=C$.
>
>因此 $AB\sim C$.
>
>取 $x=Dy$，则 $x^TBx=y^TD^TBDy=y^TCy>0$.则 $C$ 正定。
>
>又因为 $AB\sim C$，因此 $AB$ 的特征值均大于零。
>
>举例：取 $A=\begin{bmatrix}2&1\\1&1\end{bmatrix}$，$B=\begin{bmatrix}1&0\\0&2\end{bmatrix}$，则 $AB=\begin{bmatrix}2&2\\1&2\end{bmatrix}$，其特征值为 $1$ 和 $3$，均大于零，但 $AB$ 不是正定矩阵。

5. 设 $A$ 正定，证明：$|A|>0$，且 $|A+I_n|>1+|A|$。

>由于 $A$ 正定，则 $A$ 的所有特征值均大于 $0$.
>
>设 $A$ 的特征值为 $\lambda_1,\lambda_2,\dots,\lambda_n$.
>
>则 $|A|=\lambda_1\lambda_2\cdots\lambda_n>0$.
>
>$A+I_n$ 的特征值为 $\lambda+1,\lambda_2+1,\dots,\lambda_n+1$.
>
>因此 $|A+I_n|=(\lambda_1+1)(\lambda_2+1)\cdots(\lambda_n+1)>1+\lambda_1\lambda_2\cdots\lambda_n=1+|A|$.

6. 设 $A,B$ 均为 $n$ 阶（$n\ge 2$）正定矩阵，证明：$|A+B|>|A|+|B|$。

>由于 $A$ 正定，则 $A^{-\frac12}$ 存在且可逆。
>
>令 $C=A^{-\frac12}BA^{-\frac12}$，则 $C$ 为正定矩阵。
>
>则 $|A+B|=|A+A^{\frac12}CA^{\frac12}|=|A||I_n+C|$.
>
>要证 $|A+B|>|A|+|B|$，即证 $|C+I_n|>1+\dfrac{|B|}{|A|}$.
>
>又因为 $|C|=\dfrac{|B|}{|A|}$，所以只需证 $|C+I_n|>1+|C|$.
>
>由 5 可知，$|C+I_n|>1+|C|$，因此 $|A+B|>|A|+|B|$.

7. 设 $A$ 为非零半正定矩阵，$B$ 为正定矩阵，则 $AB$ 必有非零特征值。

>由于 $B$ 正定，则存在 $B^{-\frac12}$ 正定且可逆。
>
>令 $C=B^{-\frac12}AB^{-\frac12}$.
>
>令 $D=B^{-\frac12}$.
>
>则 $D^{-1}ABD=D^{-1}ADD^{-1}BD=D^{-1}AD^{-1}=C$.
>
>因此 $AB\sim C$.
>
>由于 $A$ 为非零半正定矩阵，则 $X^TAX\ge 0$.
>
>令 $X=DY$，则 $Y^TDADY=Y^TCY\ge 0$，因此 $C$ 为半正定矩阵。
>
>则 $C$ 的特征值均大于等于零，且至少有一个特征值大于零。
>
>则 $AB$ 有非零特征值。

8. 设 $A$ 为正定矩阵，$B$ 为非零**实反**对称矩阵，证明：$|A+B|>|A|$。

>由于 $A$ 正定，则 $A^{\frac12}$ 存在且可逆。
>
>令 $D=A^{\frac12}$.
>
>令 $C=D^{-1}BD^{-1}$.则 $B=DCD$.
>
>则 $|A+B|=|A+DCD|$.
>
>要证 $|A+B|>|A|$，即证 $|I_n+C|>1$.
>
>$C^T=D^{-1}(-B)D^{-1}=-C$，因此 $C$ 为实反对称矩阵。
>
>由于实反对称矩阵的特征值都是纯虚数或零，所以 $|I_n+C|>1$。

9. 设 $A$ 和 $B$ 分别为 $m$ 和 $n$ 阶的正定矩阵，试判定 $C=\begin{bmatrix}A&O\\O&B\end{bmatrix}$ 是否为正定矩阵。

>令 $f(\lambda)=|C-\lambda I_{m+n}|$.
>
>若 $a$ 为 $A$ 的特征值，则 $|A-aI_m|=0$.
>
>则 $f(a)=|C-aI_{m+n}|=|A-aI_m||B-aI_n|=0$.
>
>因此 $A$ 的特征值也是 $C$ 的特征值。
>
>同理可得，$B$ 的特征值也是 $C$ 的特征值。
>
>又因为 $A,B$ 均正定，所以其特征值均大于 $0$.
>
>因此 $C$ 的特征值均大于 $0$.
>
>又因为 $C$ 为实对称矩阵，所以 $C$ 正定。

10. 已知 $A,B,C$ 均为 $n$ 阶方阵，其中 $A$ 为正定矩阵，矩阵 $D=\begin{bmatrix}A&B\\B^{\mathrm{T}}&C\end{bmatrix}$。证明：如果 $C-B^{\mathrm{T}}A^{-1}B$ 正定，则 $D$ 正定。

>令 $P=\begin{bmatrix}I&O\\-B^TA^{-1}&I\end{bmatrix}$.
>
>$PDP^T=\begin{bmatrix}A&O\\O&C-B^TA^{-1}B\end{bmatrix}$.
>
>由于 $A$ 正定，$C-B^TA^{-1}B$ 正定，
>
>则 $PDP^T$ 正定。
>
>因此 $D$ 正定。
