1.$\boldsymbol\alpha\times\boldsymbol\beta\times\boldsymbol\gamma=(\boldsymbol\alpha\cdot\boldsymbol\gamma)\boldsymbol\beta-(\boldsymbol\alpha\cdot\boldsymbol\beta)\boldsymbol\gamma$，$\boldsymbol\alpha\times(\boldsymbol\beta\times\boldsymbol\gamma)=(\boldsymbol\alpha\cdot\boldsymbol\gamma)\boldsymbol\beta-(\boldsymbol\alpha\cdot\boldsymbol\beta)\boldsymbol\gamma$。

2. 设 $\boldsymbol a$ 和 $\boldsymbol b$ 为非零向量，且 $\boldsymbol a \cdot \boldsymbol b = 0$，$\alpha$ 为任意的数，并知 $\boldsymbol b\times\boldsymbol x=\boldsymbol a$，$\boldsymbol b\cdot\boldsymbol x=\alpha$。求 $\boldsymbol x$。

    >$\boldsymbol a \cdot \boldsymbol b = 0$，$\boldsymbol b\times\boldsymbol x=\boldsymbol a\Longrightarrow\boldsymbol a\perp\boldsymbol b$，$\boldsymbol a\perp\boldsymbol x$。
    >
    >令 $\boldsymbol x=k_1\boldsymbol a+k_2\boldsymbol b+k_3(\boldsymbol a\times\boldsymbol b)$。
    >
    >则 $0=\boldsymbol x\cdot\boldsymbol a=k_1|\boldsymbol a|^2\Longrightarrow k_1=0$。
    >
    >$\alpha=\boldsymbol x\cdot\boldsymbol b=k_2|\boldsymbol b|^2\Longrightarrow k_2=\dfrac{\alpha}{|\boldsymbol b|^2}$
    >
    >$$
    >\begin{aligned}\boldsymbol a&=\boldsymbol b\times\boldsymbol x\\&=\boldsymbol b\times(k_2\boldsymbol b+k_3(\boldsymbol a\times\boldsymbol b))\\&=k_3\boldsymbol b\times(\boldsymbol a\times\boldsymbol b)\\&=k_3(|\boldsymbol b|^2\boldsymbol a-(\boldsymbol a\cdot\boldsymbol b)\boldsymbol b)\\&=k_3|\boldsymbol b|^2\boldsymbol a\\&\Longrightarrow k_3=\dfrac{1}{|\boldsymbol b|^2}
    >\end{aligned}
    >$$。
    >
    >综上，$\boldsymbol x=\dfrac{\alpha}{|\boldsymbol b|^2}\boldsymbol b+\dfrac{1}{|\boldsymbol b|^2}(\boldsymbol a\times\boldsymbol b)$。

3. 直线和平面的方程（空间）

    (1). 平面方程：$P\in\pi\Longleftrightarrow\overrightarrow{P_0P}\perp\boldsymbol n\Longleftrightarrow\overrightarrow{P_0P}\cdot\boldsymbol n=0$。

    $\boldsymbol n=(A,B,C)$，$P_0(x_0,y_0,z_0)$，$P(x,y,z)$。

    - 点法式：$$A(x-x_0)+B(y-y_0)+C(z-z_0)=0$$

    - 一般式：$$Ax+By+Cz+D=0$$其中 $D=-Ax_0-By_0-Cz_0$。

        例：$A(2,1,0)$，$B(0,1,3)$，$C(1,2,1)$，求过 $A$、$B$、$C$ 三点的平面方程。

        >$\overrightarrow{AB}=(-2,0,3)$，$\overrightarrow{AC}=(-1,1,1)$。
        >
        >$\boldsymbol n=\begin{vmatrix}\boldsymbol i &\boldsymbol j& \boldsymbol k\\-2 &0 &3\\-1 &1 &1\end{vmatrix}=(3,1,2)$。
        >
        >平面方程：$3(x-2)+(y-1)+2(z-0)=0\Longrightarrow3x+y+2z-7=0$。

    - 参数方程：$$\begin{cases}x=x_0+At\\y=y_0+Bt\\z=z_0+Ct\end{cases}$$

    - 截距式方程：$A(a,0,0),B(0,b,0),C(0,0,c)$，$abc\not=0$，则平面方程为：$$\dfrac{x}{a}+\dfrac{y}{b}+\dfrac{z}{c}=1$$

    (2). 直线方程：$P\in L\Longleftrightarrow\overrightarrow{P_0P}\parallel\boldsymbol a\Longleftrightarrow\overrightarrow{P_0P}=t\boldsymbol a$（$\boldsymbol a=(l,m,n)$）。

    - 参数方程：$$\begin{cases}x=x_0+At\\y=y_0+Bt\\z=z_0+Ct\end{cases}$$

    - 对称式方程：$$\dfrac{x-x_0}{l}=\dfrac{y-y_0}{m}=\dfrac{z-z_0}{n}$$

    - 一般式方程：$$\begin{cases}Ax+By+Cz+D=0\\A'x+B'y+C'z+D'=0\end{cases}$$

4. 求直线 $$\begin{cases}x+y+z-7=0\\2x-3y-8z+6=0\end{cases}$$

    的点向方程。

    >$\boldsymbol a\perp\boldsymbol{n_1},\boldsymbol a\perp\boldsymbol{n_2}$。
    >
    >取 $\boldsymbol{n_1}=(1,1,1),\boldsymbol{n_2}=(2,-3,-8)$。
    >
    >$\boldsymbol{n_1}\times\boldsymbol{n_2}=\begin{vmatrix}\boldsymbol i &\boldsymbol j& \boldsymbol k\\1 &1 &1\\2 &-3 &-8\end{vmatrix}=(-5,10,-5)\parallel(1,-2,1)$。
    >
    >取 $\boldsymbol a=(1,-2,1)$。
    >
    >令 $z_0=0$，则 $$\begin{cases}x+y-7=0\\2x-3y+6=0\end{cases}$$
    >
    >解得 $x_0=3,y_0=4$。
    >
    >取 $P(3,4,0)$，则直线的点向方程为：$$\dfrac{x-3}1=\dfrac{y-4}{-2}=\dfrac{z-0}{1}$$

5.平面的位置关系

- $\pi_1\parallel\pi_2\Longleftrightarrow\boldsymbol{n_1}\parallel\boldsymbol{n_2}$。

- $\pi_1\not\parallel\pi_2$，则 $\pi_1$ 和 $\pi_2$ 的夹角 $=$ $\boldsymbol{n_1}$ 与 $\boldsymbol{n_2}$ 的夹角 $=\theta$，$\theta\in[0,\frac\pi2]$。

- $\pi_1\perp\pi_2\Longleftrightarrow\boldsymbol{n_1}\perp\boldsymbol{n_2}$。

6.直线的位置关系

- $L_1\parallel L_2\Longleftrightarrow\boldsymbol{a_1}\parallel\boldsymbol{a_2}$。

- $L_1\cap L_2=P\Longleftrightarrow [\boldsymbol{a_1}\ \boldsymbol{a_2}\ \overrightarrow{P_1P_2}]=0$ 且 $\boldsymbol{a_1}\not\parallel\boldsymbol{a_2}$。

- $L_1$ 与 $L_2$ 异面 $\Longleftrightarrow [\boldsymbol{a_1}\ \boldsymbol{a_2}\ \overrightarrow{P_1P_2}]\not=0$。


7.直线和平面的关系

- $L\parallel\pi\Longleftrightarrow\boldsymbol a\perp\boldsymbol n$。

- $L$ 与 $\pi$ 相交 $\Longleftrightarrow\theta+\varphi=\frac\pi2$，其中 $\theta$ 为 $L$ 与 $\pi$ 的夹角，$\varphi$ 为 $\boldsymbol a$ 与 $\boldsymbol n$ 的夹角。