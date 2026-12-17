# 第十四周作业（2026，正定矩阵）

> 注：原 PDF 中的红色文字以下以粗体表示。

## A组作业（**必做**）

1. 教材第五章习题 7(3)(4)，8(2)，10，12，16。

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

>
>
>

7. 设 $A$ 为非零半正定矩阵，$B$ 为正定矩阵，则 $AB$ 必有非零特征值。
8. 设 $A$ 为正定矩阵，$B$ 为非零**实反**对称矩阵，证明：$|A+B|>|A|$。
9. 设 $A$ 和 $B$ 分别为 $m$ 和 $n$ 阶的正定矩阵，试判定 $C=\begin{bmatrix}A&O\\O&B\end{bmatrix}$ 是否为正定矩阵。
10. 已知 $A,B,C$ 均为 $n$ 阶方阵，其中 $A$ 为正定矩阵，矩阵 $D=\begin{bmatrix}A&B\\B^{\mathrm{T}}&C\end{bmatrix}$。证明：如果 $C-B^{\mathrm{T}}A^{-1}B$ 正定，则 $D$ 正定。
