1. 含有零向量的向量组必然线性相关。

2. 一个向量 $\alpha$ 线性无关 $\Longleftrightarrow$ $\alpha\not=0$.

3. $\alpha_1$ 与 $\alpha_2$ 线性相关 $\Longleftrightarrow \alpha_1\parallel\alpha_2$.

4. 部分组线性相关，整体组线性相关；整体组线性无关，部分组线性无关。

5. 若向量组线性无关，则在每个向量的相同位置任意添加分量，则新向量组一定线性无关。

6. $n$ 个 $n$ 维向量线性无关，$A=\begin{bmatrix}\alpha_1&\alpha_2&\dots&\alpha_n\end{bmatrix}$，则 $\det(A)\not=0$。

7. $n+t(t\ge 1)$ 个 $n$ 维向量必线性相关。

8. 向量组的秩和矩阵的秩

    引理：向量组 $(\mathbf I) \alpha_1,\alpha_2,\dots,\alpha_r$，向量组 $(\mathbf{II})\beta_1,\beta_2,\dots,\beta_s$.

    已知 $(\mathbf I)$ 可由 $(\mathbf{II})$ 线性表示，则：

    - 当 $r>s$ 时，向量组 $(\mathbf I)$ 线性相关；

    - 向量组 $(\mathbf I)$ 线性无关时，必有 $r\le s$.

9. 极大无关组

    如果向量组 $U$ 的一个部分组 $U'=\begin{bmatrix}\alpha_1&\alpha_2&\dots&\alpha_n\end{bmatrix}$

    - $\alpha_1,\alpha_2,\dots,\alpha_n$ 线性无关；

    - $U'$ 中任意添加一个向量所得的向量组线性相关，则称 $U'$ 为 $U$ 的极大无关组。 

    - 极大无关组一般不唯一。

    - 零向量组无极大无关组。

    - $U'\subseteq U,U'\cong U$.

    - $U_1,U_2$ 均为 $U$ 的极大无关组，则 $U_1,U_2$ 所含向量个数相同。

10. 向量组的秩

    若 $U$ 是零向量组，则定义 $\operatorname r(U)=0$.

    若 $U$ 是非零向量组，则定义 $\operatorname{r}(U)$ 为其极大无关组的向量的个数。