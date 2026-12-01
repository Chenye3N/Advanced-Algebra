1. 特征值性质

- 设 $\alpha_{i,j}$ 为 $A$ 从属于 $\lambda_i$ 的特征向量，则 $\alpha$ 中所有向量线性无关。

- 

- $\operatorname{tr}(A)=\sum\lambda_i,|A|=\prod{\lambda_i}$.

- 每个特征值的几何重数不大于其代数重数。

    - 扩充基本定理：设 $\lambda_0$ 为 $A$ 的特征值，则 $A$ 从属于 $\lambda_0$ 的特征向量为 $\alpha_1,\alpha_2,\dots,\alpha_r$。则存在 $\beta_1,\beta_2,\dots,\beta_{n-r}$，使得 $\alpha_1,\alpha_2,\dots,\alpha_r,\beta_1,\beta_2,\dots,\beta_{n-r}$ 线性无关。

- 设 $A$ 为复矩阵，则线性无关的特征向量最多有 $n$ 个。

2. 矩阵的对角化

- 相似矩阵：设 $A,B$ 均为 $n$ 阶方阵，且存在可逆矩阵 $P$，使得 $P^{-1}AP=B$，则称 $A$ 相似于 $B$，记作 $A\sim B$.

- 相似的性质：

    - 自反性
    - 对称性
    - 传递性

- 相似矩阵的性质：

    - $r(A)=r(B)$.
    - $|A|=|B|$.
    - $f_A(\lambda)=f_B(\lambda)$，且特征值几何重数相同。
    - 若 $B$ 为对角阵，则称 $A$ 可相似对角化。

3. $n$ 阶方阵 $A$ 可对角化 $\Longleftrightarrow$ $A$ 有 $n$ 个线性无关的特征向量 $\Longleftrightarrow$ 每个特征值的几何重数等于代数重数 

