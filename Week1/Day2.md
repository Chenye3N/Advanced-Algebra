1. 向径：以 $O$ 为原点，点 $P$ 的向径为 $\overrightarrow{OP}$。
2. 向量的线性运算（$\overrightarrow\alpha,\overrightarrow\beta,\overrightarrow\gamma\in\mathbb R^3$）。

    - 封闭性：$k_1\overrightarrow\alpha+k_2\overrightarrow\beta\in\mathbb R^3$。

    - $\overrightarrow\alpha\parallel\overrightarrow\beta\Longleftrightarrow\overrightarrow\alpha$ 和 $\overrightarrow\beta$ 共线 $\Longleftrightarrow\exist\lambda$ 使得 $\overrightarrow\alpha=\lambda\overrightarrow\beta$ $\Longleftrightarrow\exist k_1,k_2$，使得 $k_1\overrightarrow\alpha+k_2\overrightarrow\beta=\overrightarrow 0$。

    - $\overrightarrow\alpha,\overrightarrow\beta,\overrightarrow\gamma$ 共面

        - $\overrightarrow\alpha\parallel\overrightarrow\beta$。

        - $\overrightarrow\alpha\not\parallel\overrightarrow\beta,\overrightarrow\gamma\in\pi\Longleftrightarrow\overrightarrow\gamma=\lambda\overrightarrow\alpha+\mu\overrightarrow\beta\Longleftrightarrow \exist k_1,k_2,k_3$，使得 $k_1\overrightarrow\alpha+k_2\overrightarrow\beta+k_3\overrightarrow\gamma=\overrightarrow 0$。

    - $\overrightarrow\alpha,\overrightarrow\beta,\overrightarrow\gamma$ 异面 $\Longleftrightarrow\forall k_1,k_2,k_3\not=0$，$k_1\overrightarrow\alpha+\overrightarrow\beta+\overrightarrow\gamma\not=\overrightarrow0\Longleftrightarrow k_1\overrightarrow\alpha+k_2\overrightarrow\beta+k_3\overrightarrow\gamma=\overrightarrow0$，则 $k_1=k_2=k_3=0$。

    - $\overrightarrow{e_1},\overrightarrow{e_2},\overrightarrow{e_3}$ 异面，$\forall\overrightarrow\alpha\in\mathbb R^3$，则 $\exist x,y,z\in\mathbb R$，使得 $\overrightarrow\alpha=x\overrightarrow{e_1}+y\overrightarrow{e_2}+z\overrightarrow{e_3}$。

        - 唯一性：设 $\overrightarrow\alpha=x_1\overrightarrow{e_1}+y_1\overrightarrow{e_2}+z_1\overrightarrow{e_3}=x_2\overrightarrow{e_1}+y_2\overrightarrow{e_2}+z_2\overrightarrow{e_3}$。

            则 $(x_1-x_2)\overrightarrow{e_1}+(y_1-y_2)\overrightarrow{e_2}+(z_1-z_2)\overrightarrow{e_3}=\overrightarrow0$。

            则 $x_1=x_2,y_1=y_2,z_1=z_2$。
    
        - $[0;\overrightarrow{e_1},\overrightarrow{e_2}\overrightarrow{e_3}]$ 为仿射坐标系。

            - $\overrightarrow{e_1}=\overrightarrow i,\overrightarrow{e_2}=\overrightarrow j,\overrightarrow{e_3}=\overrightarrow k$，则为直角坐标系（$\overrightarrow i,\overrightarrow j,\overrightarrow k$ 为两两正交的单位向量）。
    
    - $\overrightarrow\alpha=(x_1,y_1,z_1)\Longleftrightarrow\overrightarrow\alpha=x_1\overrightarrow i+y_1\overrightarrow j+z_1\overrightarrow k$。

        $\overrightarrow\beta=(x_2,y_2,z_2)\Longleftrightarrow\overrightarrow\beta=x_2\overrightarrow i+y_2\overrightarrow j+z_2\overrightarrow k$。

        - $\overrightarrow\alpha+\overrightarrow\beta=(x_1+x_2,y_1+y_2,z_1+z_2)$。

        - $k\in\mathbb R$，$k\overrightarrow\alpha=(kx_1,ky_1,kz_1)$。

        - $\overrightarrow\alpha\cdot\overrightarrow\beta=x_1x_2+y_1y_2+z_1z_2$（直角坐标系下内积的运算）。

        - 内积的性质

            (1). 对称性：$\overrightarrow\alpha\cdot\overrightarrow\beta=\overrightarrow\beta\cdot\overrightarrow\alpha$。

            (2). 双线性：$\overrightarrow\alpha\cdot(\overrightarrow\beta+\overrightarrow\gamma)=\overrightarrow\alpha\cdot\overrightarrow\beta+\overrightarrow\alpha\cdot\overrightarrow\gamma$。

            (3). 结合律：$(k\overrightarrow\alpha)\cdot\overrightarrow\beta=k(\overrightarrow\alpha\cdot\overrightarrow\beta)$。

            (4). 非负性：$\overrightarrow\alpha\cdot\overrightarrow\alpha=|\overrightarrow\alpha|^2\ge0$。

        - 内积的应用

            (1).$\cos\theta=\dfrac{\overrightarrow\alpha\cdot\overrightarrow\beta}{|\overrightarrow\alpha||\overrightarrow\beta|}$。

            (2).$|\overrightarrow\alpha|=\sqrt{\overrightarrow\alpha\cdot \overrightarrow \alpha}$。

            (3).$\operatorname{Proj}_{\overrightarrow\beta}(\overrightarrow\alpha)=\dfrac{\overrightarrow\alpha\cdot\overrightarrow\beta}{|\overrightarrow\beta|}\times\dfrac{\overrightarrow\beta}{|\overrightarrow\beta|}$。

3. 例：设 $\lambda_1,\lambda_2,\lambda_3\in\mathbb R$ 满足：

    $$

    \begin{cases}
    \lambda_1+\lambda_2+\lambda_3=2\\
    \lambda_1^2+\lambda_2^2+\lambda_3^2=2\\
    \lambda_1^3+\lambda_2^3+\lambda_3^3=2\\
    \lambda_1^4+\lambda_2^4+\lambda_3^4=2
    \end{cases}
    $$

    证明：$\lambda_1,\lambda_2,\lambda_3$ 中有两个为 $1$，另一个为 $0$。

    >$\rm{Proof}$：令 $\overrightarrow\alpha=(\lambda_1,\lambda_2,\lambda_3),\overrightarrow\beta=(\lambda_1^2,\lambda_2^2,\lambda_3^2)$。
    >
    >则 $|\overrightarrow\alpha|^2=\overrightarrow\alpha\cdot\overrightarrow\alpha=2$，$|\overrightarrow\beta|^2=\overrightarrow\beta\cdot\overrightarrow\beta=2$。
    >
    >$\overrightarrow\alpha\cdot\overrightarrow\beta=\lambda_1^3+\lambda_2^3+\lambda_3^3=2=|\overrightarrow\alpha||\overrightarrow\beta|\cos\theta\Rightarrow\cos\theta=1\Rightarrow\overrightarrow\alpha\parallel\overrightarrow\beta\Rightarrow\lambda_1=k\lambda_1^2,\lambda_2=k\lambda_2^2,\lambda_3=k\lambda_3^2$。
    >
    >因为 $\lambda_1+\lambda_2+\lambda_3=2$，所以 $k(\lambda_1^2+\lambda_2^2+\lambda_3^2)=2$，即 $k=1$。
    >
    >所以 $\lambda_1=\lambda_1^2,\lambda_2=\lambda_2^2,\lambda_3=\lambda_3^2$，即 $\lambda_1,\lambda_2,\lambda_3\in\{0,1\}$。
    >
    >因为 $\lambda_1+\lambda_2+\lambda_3=2$，所以 $\lambda_1,\lambda_2,\lambda_3$ 中有两个为 $1$，另一个为 $0$。
    >
    >$\rm{Q.E.D.}$

4. 二阶行列式：$\begin{vmatrix}
a_{11} & a_{12}\\
a_{21} & a_{22}
\end{vmatrix}=a_{11}a_{22}-a_{12}a_{21}$。

5. 三阶行列式：$\begin{vmatrix}
a_{11} & a_{12} & a_{13}\\
a_{21} & a_{22} & a_{23}\\
a_{31} & a_{32} & a_{33}
\end{vmatrix}=a_{11}\begin{vmatrix}
a_{22} & a_{23}\\
a_{32} & a_{33}
\end{vmatrix}-a_{12}\begin{vmatrix}
a_{21} & a_{23}\\
a_{31} & a_{33}
\end{vmatrix}+a_{13}\begin{vmatrix}
a_{21} & a_{22}\\
a_{31} & a_{32}
\end{vmatrix}$。
