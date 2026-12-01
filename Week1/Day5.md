1.求经过直线 $L:\begin{cases}2x+3y+2z-9=0\\3x-2y+3z-1=0\end{cases}$ 和点 $M(1,2,1)$ 的平面方程。

>$\boldsymbol a=\boldsymbol{n_1}\times\boldsymbol{n_2}=(1,0,-1)$。
>
>当 $x=0$ 时，$\begin{cases}3y+2z=9\\-2y+3z=1\end{cases}\Longrightarrow\begin{cases}y=\dfrac{25}{13}\\z=\dfrac{21}{13}\end{cases}$
>
>$\Longrightarrow\boldsymbol b=(1,\dfrac{1}{13},-\dfrac8{13})$。
>
>$\Longrightarrow\boldsymbol n=\boldsymbol a\times\boldsymbol b=(1,-5,1)$。
>
>$\Longrightarrow\pi:x-5y+z+8=0$。

2.求经过平面 $\pi_1:2x+3y+2z-9=0$ 和平面 $\pi_2:3x-2y+3z-1=0$ 的交线，且和$\pi_2$ 垂直的平面的方程。


>取 $\boldsymbol{n_1}=(2,3,2),\boldsymbol{n_2}=(3,-2,3)$。
>
>$\boldsymbol a=\pi_1\cap\pi_2=\boldsymbol{n_1}\times\boldsymbol{n_2}=(13,0,-13)$。
>
>$\boldsymbol n=\boldsymbol{n_2}\times\boldsymbol a=(0,13,0)$。取 $\boldsymbol n=(0,1,0)$。
>
>当 $x=0$ 时，$\begin{cases}3y+2z=9\\-2y+3z=1\end{cases}\Longrightarrow\begin{cases}y=\dfrac{25}{13}\\z=\dfrac{21}{13}\end{cases}$
>
>$\boldsymbol x=\boldsymbol n\times\boldsymbol{n_2}=(1,3,1)$。
>
>$\pi:x+3y+z+D=0$，代入点 $(0,\dfrac{25}{13},\dfrac{21}{13})$。
>
>$\Longrightarrow D=-\dfrac{96}{13}$。
>
>$\Longrightarrow\pi:x+3y+z-\dfrac{96}{13}=0$。


3.例：已知 $A(1,1,1)$ 和直线 $L:\begin{cases}x+y+z=1\\x-y+z+3=0\end{cases}$。
    
(1).将直线 $L$ 的方程化为参数方程。

(2).求平面 $\pi$，使得 $A\in\pi$ 且 $\pi\perp L$。

(3).求直线 $L_1$，使得 $A\in L_1$ 且 $L_1$ 与 $L$ 垂直相交，求 $L_1$ 的对称式方程。

>(1).$\boldsymbol a=\boldsymbol{n_1}\times\boldsymbol{n_2}=(1,0,-1)$。
>
>当 $x=0$ 时，$\begin{cases}y+z=1\\-y+z=-3\end{cases}\Longrightarrow\begin{cases}y=2\\z=-1\end{cases}$
>
>$\Longrightarrow L:\begin{cases}x=t\\y=2\\z=-1-t\end{cases}$，$t\in\mathbb R$。
>
>(2).$\pi:x-z+D=0$，代入 $A(1,1,1)$，得 $D=0$。
>
>$\Longrightarrow\pi:x-z=0$。
>
>(3).设 $\boldsymbol{a_1}=(l,m,n)$，则 $\boldsymbol{a_1}\perp\boldsymbol a$。
>
>$\Longrightarrow l-n=0$，即 $l=n$。
>
>$M(0,2,-1)\in L\Longrightarrow[\boldsymbol a\ \boldsymbol{a_1}\ \overrightarrow{AM}]=0\Longrightarrow l+3m+n=0$。
>
>$\Longrightarrow\begin{cases}l=n\\m=-\dfrac{2}{3}l\end{cases}\Longrightarrow\boldsymbol{a_1}=(3,-2,3)$。
>
>$\Longrightarrow L_1:\dfrac{x-1}3=\dfrac{y-1}{-2}=\dfrac{z-1}3$。

4.平面束方程

- 设平面 $\pi_1$ 与 $\pi_2$ 不平行，$\pi_1:A_1x+B_1y+C_1z+D_1=0$，$\pi_2:A_2x+B_2y+C_2z+D_2=0$，则过 $\pi_1\cap\pi_2$ 的平面族为：$$\pi:\lambda(A_1x+B_1y+C_1z+D_1)+\mu(A_2x+B_2y+C_2z+D_2)=0$$