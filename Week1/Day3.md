1. 向量外积
    - 方向：右手法则。
    - 大小：两个向量构成的平行四边形的面积。
    - $|\boldsymbol{a}\times\boldsymbol{b}| = |\boldsymbol{a}||\boldsymbol{b}|\sin\theta$。
    - $\boldsymbol{a}\times\boldsymbol{b}=0\Longleftrightarrow\boldsymbol{a}\parallel\boldsymbol{b}$。
    - 当 $\boldsymbol{a}$ 和 $\boldsymbol{b}$ 不平行时，$\boldsymbol a$，$\boldsymbol b$，$\boldsymbol{a}\times\boldsymbol{b}$ 构成一个右手坐标系。 
    

2. 外积性质

    - $\boldsymbol a\times\boldsymbol b=-\boldsymbol b\times\boldsymbol a$。
    - $(k\boldsymbol a)\times\boldsymbol b=k\boldsymbol a\times\boldsymbol b$。
    - $\boldsymbol a\times(\boldsymbol b+\boldsymbol c)=\boldsymbol a\times\boldsymbol b+\boldsymbol a\times\boldsymbol c$。
        - 证明：![](p.png)
    - $\boldsymbol a=x_1\boldsymbol i+y_1\boldsymbol j+z_1\boldsymbol k$，$b=x_2\boldsymbol i+y_2\boldsymbol j+z_2\boldsymbol k$。

        $\boldsymbol a\times\boldsymbol b=(y_1z_2-y_2z_1)\boldsymbol i+(z_1x_2-z_2x_1)\boldsymbol j+(x_1y_2-x_2y_1)\boldsymbol k$。

3. 外积的应用

    - 计算平行四边形面积。
    - 求向量 $\boldsymbol x$，$\boldsymbol x\perp\boldsymbol a$，$\boldsymbol x\perp\boldsymbol b$，$\boldsymbol x\parallel\boldsymbol a\times\boldsymbol b$（求法向量）。

4. $(\boldsymbol a\times \boldsymbol b)\times\boldsymbol c\not=\boldsymbol a\times(\boldsymbol b\times\boldsymbol c)$。

5. 混合积：$[\boldsymbol a\ \boldsymbol b\ \boldsymbol c]=(\boldsymbol a\times\boldsymbol b)\cdot\boldsymbol c$。

    - 几何意义：平行六面体的有向体积。
    - $(\boldsymbol a\times\boldsymbol b)\cdot\boldsymbol c=\begin{vmatrix}
    x_3 & y_3 & z_3\\
    x_1 & y_1 & z_1\\
    x_2 & y_2 & z_2
    \end{vmatrix}$。
    - $[\boldsymbol a\ \boldsymbol b\ \boldsymbol c]=[\boldsymbol b\ \boldsymbol c\ \boldsymbol a]=[\boldsymbol c\ \boldsymbol a\ \boldsymbol b]$。
    - $[\boldsymbol a\ \boldsymbol b\ \boldsymbol c]=0\Longleftrightarrow\boldsymbol a,\boldsymbol b,\boldsymbol c$ 共面。

6. $\boldsymbol d=x\boldsymbol a+y\boldsymbol b+z\boldsymbol c\Longrightarrow\boldsymbol d\cdot(\boldsymbol b\times\boldsymbol c)=x[\boldsymbol a\ \boldsymbol b\ \boldsymbol c]\Longrightarrow x=\dfrac{\boldsymbol d\cdot(\boldsymbol b\times\boldsymbol c)}{\boldsymbol a\cdot(\boldsymbol b\times\boldsymbol c)}$。

    同理，$y=\dfrac{\boldsymbol d\cdot(\boldsymbol c\times\boldsymbol a)}{\boldsymbol b\cdot(\boldsymbol c\times\boldsymbol a)},z=\dfrac{\boldsymbol d\cdot(\boldsymbol a\times\boldsymbol b)}{\boldsymbol c\cdot(\boldsymbol a\times\boldsymbol b)}$。