# 第一学期期末考试模拟题

考试版

姓名：__________　　学号：__________

## 统一背景：一个小型三维点云学习问题

某三维传感器给出四个校准样本点

$$
P_1=(1,0,0)^T,\quad P_2=(0,1,0)^T,\quad P_3=(0,0,1)^T,\quad
P_4=P_0=\left(\frac13,\frac13,\frac13\right)^T,
$$

另有点 $R=(1,1,1)^T$. 四个校准点均视为“正常样本”，其响应目标依次为

$$
t=(1,1,-2,0)^T.
$$

采用带截距的线性响应模型

$$
f_\beta(x)=\beta_0+\beta_1x_1+\beta_2x_2+\beta_3x_3,
$$

并记

$$
z(x)=\begin{bmatrix}1\\x_1\\x_2\\x_3\end{bmatrix},\qquad
X=\begin{bmatrix}
1&1&0&0\\
1&0&1&0\\
1&0&0&1\\
1&\frac13&\frac13&\frac13
\end{bmatrix},\qquad
\beta=\begin{bmatrix}\beta_0\\\beta_1\\\beta_2\\\beta_3\end{bmatrix}.
$$

本卷从几何预处理出发，训练正则化响应模型，构造二次正常域判别器，再利用验证数据选择参数，并给出新样本的类别和响应预测.

## 1 校准平面的几何与局部坐标

(1) 求过 $P_1,P_2,P_3$ 的平面 $\Pi$ 的方程. 求过 $R$ 且垂直于 $\Pi$ 的直线 $L$ 的参数方程，并求 $L$ 与 $\Pi$ 的交点及 $R$ 到 $\Pi$ 的距离.

**作答：**

>$\overrightarrow{P_1P_2}=(-1,1,0)$，$\overrightarrow{P_1P_3}=(-1,0,1)$.
>
>$\overrightarrow n=\overrightarrow{P_1P_2}\times\overrightarrow{P_1P_3}=(1,1,1)$.
>
>设 $\Pi:x+y+z+d=0$，则 $d=-1$.
>
>$\Pi:x+y+z=1$.
>
>$\overrightarrow{a_L}=\overrightarrow n=(1,1,1)$.
>
>则 $L:x=y=z$.
>
>$L$ 与 $\Pi$ 的交点 $M$ 为 $(\dfrac13,\dfrac13,\dfrac13)$.
>
>$R$ 到 $\Pi$ 的距离 $d=|RM|=\dfrac23\sqrt3$.

(2) 令

$$
e_u=\frac{1}{\sqrt2}(1,-1,0)^T,\qquad
e_v=\frac{1}{\sqrt6}(1,1,-2)^T,\qquad
n=\frac{1}{\sqrt3}(1,1,1)^T.
$$

证明 $(e_u,e_v,n)$ 是 $\mathbb{R}^3$ 的标准正交基，并证明任意 $x\in\mathbb{R}^3$ 都可唯一写成

$$
x=P_0+ue_u+ve_v+wn,\qquad (u,v,w)\in\mathbb{R}^3.
$$

说明 $w=0$ 与 $x\in\Pi$ 的等价性.

**作答：**

>由于 $|e_u|=|e_v|=|n|=1$，且 $e_u\cdot e_v=e_u\cdot n=e_v\cdot n=0$.
>
>则 $(e_u,e_v,n)$ 是 $\mathbb R^3$ 的标准正交基。
>
>则显然，所有 $x\in R^3$ 都可以唯一写成 $x=ue_u+ve_v+wn$.
>
>则所有 $x+P_0$ 都可以唯一写成 $x+P_0=P_0+ue_u+ve_v+wn$，而此与 $x=P_0+ue_u+ve_v+wn$ 等价。
>
>若 $w=0$，则 $x=(\dfrac13+\dfrac1{\sqrt2}u+\dfrac1{\sqrt6}v,\dfrac13-\dfrac1{\sqrt2}u+\dfrac1{\sqrt6}v,\dfrac13-\dfrac2{\sqrt6}v)$.
>
>则 $x+y+z-1=0$.
>
>因此 $w=0$ 等价于 $x\in\Pi$.

(3) 求 $P_1,P_2,P_3,P_0,R$ 在上述 $(u,v,w)$ 坐标下的坐标. 记前四个点的 $(u,v)$ 坐标依次为 $q_1,q_2,q_3,q_4$.

**作答：**

>对 $P_1$，$\begin{cases}\dfrac13+\dfrac1{\sqrt2}u+\dfrac1{\sqrt6}v=1\\\dfrac13-\dfrac2{\sqrt6}v=0\end{cases}$.
>
>解得 $\begin{cases}u=\dfrac{\sqrt2}2\\v=\dfrac{\sqrt6}6\end{cases}$
>
>同理可以解得 $q_2(-\dfrac{\sqrt2}2,\dfrac{\sqrt6}6)$，$q_3(0,-\dfrac{\sqrt6}3)$，$q_4(0,0)$.
>
>$R(1,1,1)$.
>
>对 $R$，$\begin{cases}\dfrac13+\dfrac1{\sqrt2}u+\dfrac1{\sqrt6}v+\dfrac1{\sqrt3}w=1\\\dfrac13-\dfrac1{\sqrt2}u+\dfrac1{\sqrt6}v+\dfrac1{\sqrt3}w=1\\\dfrac13-\dfrac2{\sqrt6}v+\dfrac1{\sqrt3}w=1\end{cases}$
>
>解得：$\begin{cases}u=0\\v=0\\w=\dfrac{2\sqrt3}3\end{cases}$

## 2 行列式、体积与数据散布

承接第 1 题，令

$$
T=\begin{bmatrix}e_u&e_v&n\end{bmatrix},\qquad
Q=\begin{bmatrix}q_1&q_2&q_3&q_4\end{bmatrix},
$$

并以三点向量为列构造

$$
B=\begin{bmatrix}P_1-P_0&P_2-P_0&R-P_0\end{bmatrix},\qquad
C=\begin{bmatrix}P_1-P_0&P_2-P_0&P_3-P_0\end{bmatrix}.
$$

(1) 计算 $\det T$，并解释其几何意义.

**作答：**

>$T$ 为正交矩阵，$\det T=1$.
>
>几何意义：$xT$ 表示将 $x$ 旋转。

(2) 计算 $\det B$ 与 $\det C$，由此说明 $R$ 与校准平面的位置关系，并求以 $P_0,P_1,P_2,R$ 为顶点的四面体体积.

**作答：**

>$B=\begin{bmatrix}\frac23&-\frac13&\frac23\\-\frac13&\frac23&\frac23\\-\frac13&-\frac13&\frac23\end{bmatrix}$，$C=\begin{bmatrix}\frac23&-\frac13&-\frac13\\-\frac13&\frac23&-\frac13\\-\frac13&-\frac13&\frac23\end{bmatrix}$.
>
>$\det B=-\dfrac23$，$\det C=0$.
>
>因此 $R$ 在 $\Pi$ 的上方。
>
>四面体体积 $V=\dfrac16|\det B|=\dfrac19$.

(3) 计算 $QQ^T$. 再利用第 1 题的平面方程证明 $\det X=0$.

**作答：**

>$Q=\begin{bmatrix}\dfrac{\sqrt2}2&-\dfrac{\sqrt2}2&0&0\\\dfrac{\sqrt6}6&\dfrac{\sqrt6}6&-\dfrac{\sqrt6}3&0\end{bmatrix}$
>
>$QQ^T=\begin{bmatrix}1&0\\0&1\end{bmatrix}=I_2$.
>
>$|X|\xrightarrow{3r_4-r_1-r_2-r_3}=0$.

## 3 响应参数的线性相关性与基础解系

(1) 求 $\operatorname{rank} X$，判断 $X$ 的四个列向量是线性相关还是线性无关，并求齐次线性方程组 $X\beta=0$ 的一个基础解系.

**作答：**

(2) 证明非齐次方程组 $X\beta=t$ 有解，并写出其全部解，明确任意解与基础解系之间的关系.

**作答：**

(3) 任取第 (2) 问通解中的两个不同参数 $\beta,\tilde\beta$. 证明它们在平面 $\Pi$ 上给出相同的响应预测；再计算它们在 $R$ 处的预测差，并解释仅凭训练数据为何不能唯一确定平面外的预测.

**作答：**

## 4 分块矩阵与岭回归的原始—对偶求解

引入岭回归目标

$$
J_\lambda(\beta)=\|X\beta-t\|^2+\lambda\|\beta\|^2,\qquad \lambda>0.
$$

(1) 写出最优参数满足的法方程. 引入对偶变量

$$
\alpha=\frac{t-X\beta}{\lambda},
$$

证明 $(\beta,\alpha)$ 满足分块线性系统

$$
\begin{bmatrix}
I_4&-X^T\\
X&\lambda I_4
\end{bmatrix}
\begin{bmatrix}\beta\\\alpha\end{bmatrix}
=
\begin{bmatrix}0\\t\end{bmatrix},
$$

并通过分块消元证明

$$
\beta=X^T\alpha,\qquad (G+\lambda I_4)\alpha=t,\qquad G:=XX^T.
$$

**作答：**

(2) 计算 $G$，验证 $Gt=t$，进而求出 $\alpha_\lambda$ 与唯一的岭回归参数 $\beta_\lambda$ 的显式表达式.

**作答：**

(3) 求 $\displaystyle\lim_{\lambda\to0^+}\beta_\lambda$，并用第 3 题通解说明该极限为何恰为最小范数插值解. 再求训练拟合向量 $X\beta_\lambda$ 及预测值 $f_{\beta_\lambda}(R)$.

**作答：**

## 5 对偶 Gram 矩阵的特征多项式与谱逆

(1) 写出 $G$ 的特征多项式 $f_G(\mu)=\det(\mu I_4-G)$ 的因式分解，并注明各特征值的代数重数.

**作答：**

(2) 对实对称正定矩阵 $A$，设其最大、最小特征值分别为 $\lambda_n,\lambda_1$，定义谱条件数 $\kappa_2(A)=\lambda_n/\lambda_1$. 求 $G+\lambda I_4$ 的谱条件数，证明它关于 $\lambda$ 严格递减；并结合第 4 题说明增大 $\lambda$ 对数值稳定性与参数收缩的影响.

**作答：**

## 6 由谱逆构造正定二次型与椭球

对任意 $x\in\mathbb{R}^3$，定义对偶嵌入及其位移

$$
k(x)=Xz(x),\qquad k_0=k(P_0),\qquad \delta(x)=k(x)-k_0,
$$

并定义正则化对偶度量

$$
r_\lambda^2(x)=\delta(x)^T(G+\lambda I_4)^{-1}\delta(x).
$$

仍使用第 1 题坐标 $x=P_0+ue_u+ve_v+wn$，记 $s=(u,v)^T$.

(1) 证明

$$
\delta(x)=Q^Ts+\frac{w}{\sqrt3}\mathbf{1}_4,\qquad
\mathbf{1}_4=(1,1,1,1)^T.
$$

**作答：**

(2) 利用第 2 题 $QQ^T=I_2$ 及第 5 题谱逆公式，证明

$$
r_\lambda^2(x)=\frac{u^2+v^2}{1+\lambda}+\frac{4w^2}{3\lambda+16}.
$$

**作答：**

(3) 写出该二次型在 $(u,v,w)$ 坐标下的矩阵，证明它正定. 对 $\rho>0$，识别曲面 $r_\lambda^2(x)=\rho$ 的类型，并求其中心与三条半轴长.

**作答：**

## 7 正定二次判别器与正常域

先取 $\lambda=1$. 规定：若 $r_1^2(x)\le\rho$，则将 $x$ 判为“正常”；否则判为“异常”.

(1) 以四个校准点 $P_1,P_2,P_3,P_0$ 全部为正常样本，求能包含全部训练点的最小阈值 $\rho_0$. 写出此时判别曲面的标准方程，并指出其半轴长.

**作答：**

(2) 用上述最小阈值分别判别

$$
R=(1,1,1)^T,\qquad R'=P_0+2n.
$$

**作答：**

(3) 利用第 4 题岭回归结果，计算 $R$ 与 $R'$ 的响应预测值，并解释为什么响应预测本身不能代替本题的二次正常域判别.

**作答：**

## 8 验证集调参与完整学习模型

增加两个带标签的验证点：

**正常点：** $a=P_0+e_u,\quad (u,v,w)=(1,0,0)$;

**异常点：** $b=P_0+\sqrt3\,n,\quad (u,v,w)=(0,0,\sqrt3)$.

仍采用规则“$r_\lambda^2(x)\le\rho$ 判正常，否则判异常”，并记

$$
s_a(\lambda)=r_\lambda^2(a),\qquad s_b(\lambda)=r_\lambda^2(b).
$$

(1) 求 $s_a(\lambda),s_b(\lambda)$. 证明存在阈值 $\rho$ 使正常点 $a$ 被接受且异常点 $b$ 被拒绝，当且仅当 $\lambda>4/9$；并写出此时所有可行阈值的区间.

**作答：**

(2) 定义验证间隔

$$
m(\lambda)=s_b(\lambda)-s_a(\lambda).
$$

在 $\lambda>4/9$ 上求使 $m(\lambda)$ 最大的 $\lambda_*$，并取位于两个验证得分正中间的阈值 $\rho_*$. 求 $m(\lambda_*)$ 及此时两侧间隔.

**作答：**

(3) 写出 $(\lambda_*,\rho_*)$ 对应的最终判别曲面与响应预测公式. 对新样本

$$
x_*=P_0+\frac12e_u+\frac13e_v+\frac12n
$$

给出“正常/异常”的类别判断及响应预测值.

**作答：** 
