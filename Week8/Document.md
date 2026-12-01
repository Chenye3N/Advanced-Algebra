### 矩阵及其运算

1. 平面坐标系旋转

    - 对于点 $P(x,y)$，绕原点旋转角度 $\theta$ 后的新坐标为：$P'(x',y') = (x\cos\theta - y\sin\theta, x\sin\theta + y\cos\theta)$.

    - 用矩阵表示，$\begin{bmatrix}x' \\ y' \end{bmatrix} = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}$.

2. 常见矩阵

    - 零矩阵：$\mathbf{O}_{3\times2} = \begin{bmatrix}0&0\\0&0\\0&0\end{bmatrix}$

    - 方阵：$\mathbf{A}=(a_{ij})_{n\times n}$.

        - 单位阵：$\mathbf{I}_n = \begin{bmatrix}1&0&\cdots&0\\0&1&\cdots&0\\\vdots&\vdots&\ddots&\vdots\\0&0&\cdots&1\end{bmatrix}$

        - 上（下）三角阵：$\mathbf{A}=(a_{i,j})$，$A=\begin{bmatrix}a_{11}&a_{12}&\cdots&a_{1n}\\0&a_{22}&\cdots&a_{2n}\\\vdots&\vdots&\ddots&\vdots\\0&0&\cdots&a_{nn}\end{bmatrix}$（上三角阵），$\mathbf{A}=\begin{bmatrix}a_{11}&0&\cdots&0\\a_{21}&a_{22}&\cdots&0\\\vdots&\vdots&\ddots&\vdots\\a_{n1}&a_{n2}&\cdots&a_{nn}\end{bmatrix}$（下三角阵）。

        - 对角阵：$\mathbf{D}=\begin{bmatrix}a_{11}&0&\cdots&0\\0&a_{22}&\cdots&0\\\vdots&\vdots&\ddots&\vdots\\0&0&\cdots&a_{nn}\end{bmatrix}=\operatorname{diag}(a_{11}, a_{22}, \ldots, a_{nn})$.

    - 行矩阵和列矩阵
        - 行矩阵：$\mathbf{A} = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} \end{bmatrix}$
        - 列矩阵：$\mathbf{B} = \begin{bmatrix} b_{11} \\ b_{21} \\ \vdots \\ b_{n1} \end{bmatrix}$

3. 同型矩阵

   - 给定矩阵 $\mathbf{A},\mathbf{B}$，若两个矩阵的行数和列数相同，则称它们是同型矩阵，记作 $\mathbf{A} \sim \mathbf{B}$.

   - 若对于同型矩阵 $\mathbf{A}=(a_{ij})$ 和 $\mathbf{B}=(b_{ij})$，有 $a_{ij}=b_{ij}$，则称它们相等，记作 $\mathbf{A} = \mathbf{B}$.

4. 矩阵的线性运算

    (1). 矩阵加法

    - 若 $\mathbf{A}=(a_{ij})_{m\times n}$，$\mathbf{B}=(b_{ij})_{m\times n}$，则 $\mathbf{A}+\mathbf{B}=(a_{ij}+b_{ij})_{m\times n}$.

    (2). 矩阵数乘

    - 若 $\mathbf{A}=(a_{ij})_{m\times n}$，则 $k\mathbf{A}=(ka_{ij})_{m\times n}$.
    
    (3). 运算律

    - 交换律：$\mathbf{A}+\mathbf{B}=\mathbf{B}+\mathbf{A}$.

    - 结合律：$(\mathbf{A}+\mathbf{B})+\mathbf{C}=\mathbf{A}+(\mathbf{B}+\mathbf{C})$.

    - 分配律：$k(\mathbf{A}+\mathbf{B})=k\mathbf{A}+k\mathbf{B}$.

    - 零元：$\mathbf{A}+\mathbf{O}=\mathbf{A}$.

    - 负元：存在 $B$，使得 $\mathbf{A}+\mathbf{B}=\mathbf{O}$，则称 $\mathbf{B}$ 为 $\mathbf{A}$ 的负矩阵，记作 $\mathbf{B}=-\mathbf{A}$.

5. 矩阵乘法（二元运算）

    - $\mathbf{A}=(a_{ij})_{m\times s}$，$\mathbf{B}=(b_{ij})_{s\times n}$.

    - 定义 $\mathbf{C}=\mathbf{AB}=(c_{ij})_{m\times n}$，其中 $c_{ij}=\sum\limits_{k=1}^{s}a_{ik}b_{kj}$.

6. 线性方程组

    - $\begin{cases}a_{11}x_1+a_{12}x_2+\cdots+a_{1n}x_n=b_1\\a_{21}x_1+a_{22}x_2+\cdots+a_{2n}x_n=b_2\\\vdots\\a_{m1}x_1+a_{m2}x_2+\cdots+a_{mn}x_n=b_m\end{cases}$

    - $\begin{bmatrix}a_{i1}&a_{i2}&\cdots&a_{in}\end{bmatrix}\begin{bmatrix}x_1\\x_2\\\vdots\\x_n\end{bmatrix}=b_i$.

    - 令 $\mathbf{A}=\begin{bmatrix}a_{11}&a_{12}&\cdots&a_{1n}\\a_{21}&a_{22}&\cdots&a_{2n}\\\vdots&\vdots&\ddots&\vdots\\a_{m1}&a_{m2}&\cdots&a_{mn}\end{bmatrix}$，$\mathbf{x}=\begin{bmatrix}x_1\\x_2\\\vdots\\x_n\end{bmatrix}$，$\mathbf{b}=\begin{bmatrix}b_1\\b_2\\\vdots\\b_m\end{bmatrix}$，则线性方程组可写为 $\mathbf{Ax}=\mathbf{b}$.

7. 矩阵乘法运算律

    - 矩阵乘法不满足交换律。
    
        - 若 $\mathbf{AB}$ 和 $\mathbf{BA}$ 都存在，若 $\mathbf{A}=(a_{i,j})_{n\times m}$，则 $\mathbf{B}=(b_{i,j})_{m\times n}$，$\mathbf{AB}=(c_{i,j})_{n\times n}$，$\mathbf{BA}=(d_{i,j})_{m\times m}$.

        - 若 $\mathbf{AB}\not=\mathbf{BA}$，此时 $\mathbf{A}$ 和 $\mathbf{B}$ 均为方阵。

    - $\mathbf{I_mA}=\mathbf{AI_n}=\mathbf{A}$.

    - 结合律：$(\mathbf{AB})\mathbf{C}=\mathbf{A}(\mathbf{BC})$.

    - $k\mathbf{AB}=(k\mathbf{A})\mathbf{B}=\mathbf{A}(k\mathbf{B})$.

    - 矩阵乘法不满足消去律：$\mathbf{AB}=\mathbf{AC}$ 不一定推出 $\mathbf{B}=\mathbf{C}$.

    - 分配律：$\mathbf{A}(\mathbf{B}+\mathbf{C})=\mathbf{AB}+\mathbf{AC}$，$(\mathbf{A}+\mathbf{B})\mathbf{C}=\mathbf{AC}+\mathbf{BC}$.

8. 转置

    - 定义：若 $\mathbf{A}=(a_{ij})_{m\times n}$，则 $\mathbf{A}^T=(a_{ji})_{n\times m}$.

    - 性质：

        1. $(\mathbf{A}^T)^T=\mathbf{A}$

        2. $(\mathbf{A}+\mathbf{B})^T=\mathbf{A}^T+\mathbf{B}^T$

        3. $(k\mathbf{A})^T=k\mathbf{A}^T$

        4. $(\mathbf{AB})^T=\mathbf{B}^T\mathbf{A}^T$

9. 方阵的行列式性质

    - $|\mathbf{A}|=|\mathbf{A}^T|$.

    - $|k\mathbf{A}|=k^n|\mathbf{A}|$.

    - $|\mathbf{AB}|=|\mathbf{A}||\mathbf{B}|$.

10. 方阵的幂：$\mathbf{A}^k=\underbrace{\mathbf{A}\mathbf{A}\cdots\mathbf{A}}_{k\text{个}}$.

    性质：

    - $\mathbf{A}^0=\mathbf{I}$

    - $\mathbf{A}^{m+n}=\mathbf{A}^m\mathbf{A}^n$

    - $(\mathbf{A}^m)^n=\mathbf{A}^{mn}$

    - $(\mathbf{AB})^n=\mathbf{A}^n\mathbf{B}^n$

    - $(\mathbf{A}+\mathbf{B})^2=\mathbf{A}^2+\mathbf{AB}+\mathbf{BA}+\mathbf{B}^2\not=\mathbf{A}^2+2\mathbf{AB}+\mathbf{B}^2$.

11. 结论

- $|r(\mathbf{A})-r(\mathbf{B})|\le r(\mathbf{A}+\mathbf{B})\le r(\mathbf{A})+r(\mathbf{B})$.

- $r(\mathbf{A})+r(\mathbf{B})-n \le r(\mathbf{AB})\le \min\{r(\mathbf{A}),r(\mathbf{B})\}$.

- 若 $\mathbf{A}\mathbf{B}=\mathbf{O}$，则 $r(\mathbf{A})+r(\mathbf{B})\le n$.

12. 伴随矩阵

    $\mathbf{A^*A}=\mathbf{AA^*}=|\mathbf A|\mathbf{I_n}$.

13. 逆矩阵

- 给定一个 $n$ 阶方阵 $\mathbf A=(a_{ij})_{n\times n}$，若存在 $\mathbf B$ 使得 $\mathbf{AB}=\mathbf{BA}=\mathbf{I_n}$，则称矩阵 $\mathbf A$ 可逆，且 $\mathbf B=\mathbf{A}^{-1}$.

    - 不是所有 $n$ 阶方阵可逆。

        $|\mathbf{AB}|=|\mathbf A||\mathbf B|\Rightarrow |\mathbf A|\not=0$.

    - 若 $\mathbf A\neq0$，则 $\mathbf A$ 可逆。

        $\mathbf{AA^*}=|\mathbf A|\mathbf{I_n}\Rightarrow \mathbf{A}^{-1}=\dfrac{\mathbf{A^*}}{|\mathbf A|}$

    - 若 $\mathbf A$ 可逆，则 $\mathbf A^{-1}$ 唯一。

    - $\mathbf{AB}=\mathbf{BA}=\mathbf{I_n}$.

14. 逆矩阵的性质（$\mathbf A,\mathbf B,\mathbf{A_i}$ 为方阵。）

- $(\mathbf A^{-1})^{-1}=\mathbf A$.

- $k\neq0,(k\mathbf A)^{-1}=\dfrac 1k\mathbf A^{-1}$.

- $(\mathbf A^T)^{-1}=(\mathbf A^{-1})^T$.

- $|\mathbf A^{-1}|=\dfrac1{|\mathbf A|}$.

- 若 $\mathbf A,\mathbf B$ 可逆，则 $\mathbf{AB}$ 可逆，$(\mathbf{AB})^{-1}=\mathbf B^{-1}\mathbf A^{-1}$.