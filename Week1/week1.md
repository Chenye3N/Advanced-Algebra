1. 判断下列数集是不是数域并说明理由：

    (1).所有偶数全体。
   
   > 不是。
   >
   > 令 $G=\{2k|k\in \mathbb{R}\}$，$\exists 4\in G$，$6\in G$，$4\div 6=\dfrac{2}{3}\not\in G$。
   
    (2).所有形如 $a+b\sqrt3$ 的数的全体，其中 $a,b\in\mathbb{Q}$。
   
   > 是。
   >
   > 令 $G=\{a+b\sqrt{3}|a,b\in\mathbb{Q}\}$。令 $x=a+b\sqrt3$，$y=c+d\sqrt3$。则有：
   >
   > $x+y=(a+c)+(b+d)\sqrt3\in G$；
   >
   > $x-y=(a-c)+(b-d)\sqrt3\in G$；
   >
   > $x\times y=(ac+3bd)+(ad+bc)\sqrt3\in G$；
   >
   > $x\div y=\dfrac{a+b\sqrt3}{c+d\sqrt3}=\dfrac{(ac-3bd)+(bc-ad)\sqrt3}{c^2-3d^2}\in G$。
   >
   > 所以 $G$ 是数域。
   
    (3).所有形如 $a+b\sqrt{-1}$ 的数的全体，其中 $a,b\in \mathbb Q$。
   
   > 是。
   >
   > 令 $G=\{a+b\mathrm{i}|a,b\in\mathbb{Q}\}$。令 $x=a+b\mathrm{i}$，$y=c+d\mathrm{i}$。则有：
   >
   > $x+y=(a+c)+(b+d)\mathrm{i}\in G$；
   >
   > $x-y=(a-c)+(b-d)\mathrm{i}\in G$；
   >
   > $x\times y=(ac-bd)+(ad+bc)\mathrm{i}\in G$;
   >
   > $x\div y=\dfrac{a+b\mathrm{i}}{c+d\mathrm{i}}=\dfrac{(ac+bd)+(bc-ad)\mathrm{i}}{c^2+d^2}\in G$。
   >
   > 所以 $G$ 为数域。
   
    (4).所有形如 $a+b\sqrt2+c\sqrt3$ 的数的全体，其中 $a,b,c\in \mathbb Q$。
   
   > 不是。
   >
   > 令 $G=\{a+b\sqrt2+c\sqrt3|a,b,c\in \mathbb Q\}$。$\exists \sqrt2\in G$，$\sqrt3\in G$，$\sqrt 2\times \sqrt3=\sqrt6 \not\in G$。
   
    (5).所有形如 $a+b\sqrt[3]{2}+c\sqrt[3]4$ 的数，其中 $a,b,c\in \mathbb Q$。
   
   > 是。
   >
   > 令 $G=\{a+b\sqrt[3]2+c\sqrt[3]4|a,b,c\in\mathbb Q\}$。令 $x=a+b\sqrt[3]2+c\sqrt[3]4$，$y=d+e\sqrt[3]2+f\sqrt[3]4$。
   >
   > $x+y=(a+d)+(b+e)\sqrt[3]2+(c+f)\sqrt[3]4\in G$；
   >
   > $x-y=(a-d)+(b-e)\sqrt[3]2+(c-f)\sqrt[3]4\in G$；
   >
   > $x\times y=(ad+2bf+2ce)+(bd+ae+2cf)\sqrt[3]2+(af+cd+be)\sqrt[3]4\in G$。
   >
   > $x\div y=\dfrac{a+b\sqrt[3]2+c\sqrt[3]4}{d+e\sqrt[3]2+f\sqrt[3]4}=\dfrac{(a+b\sqrt[3]2+c\sqrt[3]4)((d^2-2ef)+(2f^2-ed)\sqrt[3]{2}+(e^2-df)\sqrt[3]{4})}{d^3+2e^3+4f^3-6def}\in G$。
   >
   > 所以 $G$ 是数域。
   
    (6).所有可以表示成形式 $\dfrac{\sum\limits_{i=0}^n a_i\pi^i}{\sum\limits_{j=0}^m b_j\pi^j}$ 的数，其中 $n,m\in \mathbb N$。
   
   > 是。
   >
   > 令 $G=\{\dfrac{\sum\limits_{i=0}^n a_i\pi^i}{\sum\limits_{j=0}^m b_j\pi^j}|n,m\in \mathbb N\}$。令 $x=\dfrac{\sum\limits_{i=0}^n a_i\pi^i}{\sum\limits_{j=0}^m b_j\pi^j}$，$y=\dfrac{\sum\limits_{i=0}^p c_i\pi^i}{\sum\limits_{j=0}^q d_j\pi^j}$。则有：
   >
   > $x+y=\dfrac{\sum\limits_{i=0}^n a_i\pi^i\sum\limits_{j=0}^q d_j\pi^j+\sum\limits_{i=0}^p c_i\pi^i\sum\limits_{j=0}^m b_j\pi^j}{\sum\limits_{j=0}^m b_j\pi^j\sum\limits_{j=0}^q d_j\pi^j}\in G$；
   >
   > $x-y=\dfrac{\sum\limits_{i=0}^n a_i\pi^i\sum\limits_{j=0}^q d_j\pi^j-\sum\limits_{i=0}^p c_i\pi^i\sum\limits_{j=0}^m b_j\pi^j}{\sum\limits_{j=0}^m b_j\pi^j\sum\limits_{j=0}^q d_j\pi^j}\in G$；
   >
   > $x\times y=\dfrac{\sum\limits_{i=0}^n a_i\pi^i\sum\limits_{i=0}^p c_i\pi^i}{\sum\limits_{j=0}^m b_j\pi^j\sum\limits_{j=0}^q d_j\pi^j}\in G$；
   >
   > $x\div y=\dfrac{\sum\limits_{i=0}^n a_i\pi^i\sum\limits_{j=0}^q d_j\pi^j}{\sum\limits_{j=0}^m b_j\pi^j\sum\limits_{i=0}^p c_i\pi^i}\in G$。
   >
   > 所以 $G$ 是数域。

2. 设 $n\in \mathbb N^{+}$，计算 $\sum\limits_{i=1}^n \dbinom{n}{i}\times 6^{i-1}$。

   >由二项式定理，$\sum\limits_{i=0}^n \dbinom{n}{i}\times 6^{i}=(6+1)^n=7^n$。
   >
   >因此 $\sum\limits_{i=1}^n \dbinom{n}{i}\times 6^{i}=7^n-1$。
   >
   >因此 $\sum\limits_{i=1}^n \dbinom{n}{i}\times 6^{i-1}=\dfrac{7^n-1}6$。

3. 设 $\overrightarrow a=(3,-1,-2)$，$\overrightarrow b=(1,1,z)$，$\overrightarrow a$ 和 $\overrightarrow b$ 夹角为 $\varphi$，问 $z$ 为何值时 $\varphi$ 最小？求出此最小值。
   
   > $\cos\varphi=\dfrac{3-1-2z}{\sqrt{14}\sqrt{z^2+2}}$
   >
   > 令 $f(z)=\dfrac{1-z}{\sqrt{z^2+2}}$，则 $\cos\varphi=\dfrac{2}{\sqrt{14}}f(z)$。
   >
   > $f(z)^2=\dfrac{z^2-2z+1}{z^2+2}=1-\dfrac{2z+1}{z^2+2}=1-\dfrac{2}{z-\frac12+\dfrac{\frac94}{z+\frac12}}$。
   >
   > 当 $z=-\dfrac 12$ 时，$f(z)^2$ 取最大值为 $1$，此时 $\cos\varphi=\dfrac{\sqrt{14}}7$，$\varphi=\arccos{\dfrac{\sqrt{14}}7}$。

4. 已知点 $A(1,2,0)$，点 $B(0,2,2)$，试求 $z$ 轴上一点 $C$，使三角形 $ABC$ 面积最小。
   
   > 设 $C(0,0,x)$。令 $|BC|=a$，$|AC|=b$，$|AB|=c$。
   >
   > 则 $a^2=(x-2)^2+4$，$b^2=x^2+5$，$c^2=5$。
   >
   > $S=\dfrac 12\sqrt{b^2c^2-(\dfrac{b^2+c^2-a^2}{2})^2}=\dfrac 12\sqrt{5x^2+25-(2x+1)^2}=\dfrac12\sqrt{x^2-4x+24}$。
   >
   > 当 $x=2$ 时，$S_{\min}=\sqrt 5$。

5. 设 $\overrightarrow a,\overrightarrow b$ 为非零向量，其夹角为 $\dfrac{\pi}3$，且 $|\overrightarrow b|=1$，求：

   $$
   \lim\limits_{x\to0}\dfrac{|\overrightarrow a+x\overrightarrow b|-|\overrightarrow a|}{x}
   $$

   >假设 $x>0$。
   >
   >设在三条边长度分别为 $|\overrightarrow a|,x,|\overrightarrow a+x\overrightarrow b|$ 的三角形中，设边长 $x$ 的边的对角为 $\theta$。
   >
   >所以 $\dfrac{|\overrightarrow a|}{\sin{(\frac\pi 3-\theta)}}=\dfrac{|\overrightarrow a+x\overrightarrow b|}{\sin\frac{2\pi}3}=\dfrac{x}{\sin\theta}$。令 $y=|\overrightarrow a+x\overrightarrow b|$。
   >$$
   >\begin{aligned}
   \lim\limits_{x\to0}\dfrac{|\overrightarrow a+x\overrightarrow b|-|\overrightarrow a|}{x} &=\lim\limits_{\theta\to0}\dfrac{y-\dfrac{\sin{(\frac\pi3-\theta)}}{\sin\frac{2\pi}3}y}{\dfrac{\sin\theta}{\sin\frac{2\pi}3}y}\\
   &=\lim\limits_{\theta\to0}\dfrac{\frac{\sqrt3}2-\sin(\frac\pi3-\theta)}{\sin\theta}\\
   &=\lim\limits_{\theta\to0}\dfrac{\frac{\sqrt3}{2}(1-\cos\theta)+\frac12\sin\theta}{\sin\theta}\\
   &=\dfrac12
   >\end{aligned}
   >$$
   >$x<0$ 时同理，因此原式 $=\dfrac12$。

6. 设 $(\overrightarrow a\times \overrightarrow b)\cdot \overrightarrow c=2$，求 $[(\overrightarrow a+\overrightarrow b)\times(\overrightarrow b+\overrightarrow c)]\cdot(\overrightarrow c+\overrightarrow a)$。
   
   > $$
   > \begin{aligned} [(\overrightarrow a+\overrightarrow b)\times(\overrightarrow b+\overrightarrow c)]\cdot(\overrightarrow c+\overrightarrow a)&=(\overrightarrow a\times\overrightarrow b+\overrightarrow a\times \overrightarrow c+\overrightarrow b\times\overrightarrow b+\overrightarrow b\times \overrightarrow c)\cdot(\overrightarrow c+\overrightarrow a)\\ &=\overrightarrow a\times\overrightarrow b\cdot \overrightarrow c+\overrightarrow a\times \overrightarrow b\cdot\overrightarrow a+\overrightarrow a\times \overrightarrow c\cdot \overrightarrow c+\overrightarrow a\times \overrightarrow c\cdot \overrightarrow a+\overrightarrow b\times \overrightarrow b\cdot(\overrightarrow a+\overrightarrow c)+\overrightarrow b\times\overrightarrow c\cdot\overrightarrow c+\overrightarrow b\times\overrightarrow c\cdot\overrightarrow a\\ 
&=2+0+0+0+0+0+2=4\end{aligned}
   > $$

7. 在三角形 $ABC$ 中，设 $O$ 是外心，$G$ 是重心，$H$ 是垂心，证明：
   
   $$
   \overrightarrow{OG}=\dfrac{\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}}3,\overrightarrow{OH}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}
   $$
   
   

   > 以 $O$ 为原点建系，$G$ 的坐标为 $ABC$ 坐标的算数平均数，因此 $G    (\dfrac{x_A+x_B+x_C}3,\dfrac{y_A+y_B+y_C}3)$。
   >
   >    所以 $\overrightarrow{OG}=\dfrac{\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}}3$。
   >
   >    令 $\overrightarrow h=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$，$H'$ 为 $\overrightarrow h$ 所表示的点。
   >
   >    $\overrightarrow{AH'}\cdot \overrightarrow{BC}=(\overrightarrow h-\overrightarrow{OA})\cdot(\overrightarrow{OC}+\overrightarrow{OB})=(\overrightarrow{OB}-\overrightarrow{OC})\cdot(\overrightarrow{OC}-\overrightarrow{OB})=0$。
   >
   >    所以 $AH'\perp BC$。
   >
   >    同理，$BH'\perp AC$，$CH'\perp AB$。
   >
   >    所以 $H'$ 为垂心，$H=H'$。
   >
   >    所以 $\overrightarrow{OH}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$。

8. 设 $O,A,B,C$ 四点不共面，令 $\overrightarrow\alpha=\overrightarrow{OA}$，$\overrightarrow\beta=\overrightarrow{OB}$，$\overrightarrow\gamma=\overrightarrow{OC}$，$A,B,C$ 所在平面为 $\pi$。证明：点 $O$ 到平面 $\pi$ 的距离为：
   
   $$
   d=\dfrac{[\overrightarrow\alpha \overrightarrow\beta \overrightarrow\gamma]}{|(\overrightarrow\beta-\overrightarrow\alpha)\times(\overrightarrow\gamma-\overrightarrow\alpha)|}
   $$
   
   >平面 $\pi$ 的法向量为 $\overrightarrow{AB}\times\overrightarrow{AC}$，即 $(\overrightarrow\beta-\overrightarrow\alpha)\times(\overrightarrow\gamma-\overrightarrow\alpha)$。记此法向量为 $\overrightarrow n$。
   > $$
   >\begin{aligned}
   >d &=|\overrightarrow\alpha|\times\cos<\overrightarrow\alpha,\overrightarrow n>\\
   >&=\dfrac{\overrightarrow n\cdot\overrightarrow\alpha}{|\overrightarrow n|}\\
   >&=\dfrac{\overrightarrow\beta\times\overrightarrow\gamma\cdot\overrightarrow\alpha}{|(\overrightarrow\beta-\overrightarrow\alpha)\times(\overrightarrow\gamma-\overrightarrow\alpha)|}\\
   >&=\dfrac{[\overrightarrow\alpha \overrightarrow\beta \overrightarrow\gamma]}{|(\overrightarrow\beta-\overrightarrow\alpha)\times(\overrightarrow\gamma-\overrightarrow\alpha)|}
   >\end{aligned}
   >$$

9. 设 $\overrightarrow\alpha,\overrightarrow\beta,\overrightarrow\gamma$ 为几何向量，求证：$(\overrightarrow\alpha\times\overrightarrow\beta)\times\overrightarrow\gamma+(\overrightarrow\beta\times\overrightarrow\gamma)\times\overrightarrow\alpha+(\overrightarrow\gamma\times\overrightarrow\alpha)\times\overrightarrow\beta=0$。
   
   >$$
   >\begin{aligned}
   >左边&=(\overrightarrow\alpha\cdot\overrightarrow\gamma)\overrightarrow\beta-(\overrightarrow\beta\cdot\overrightarrow\gamma)\overrightarrow\alpha+(\overrightarrow\beta\cdot\overrightarrow\alpha)\overrightarrow\gamma-(\overrightarrow\gamma\cdot\overrightarrow\alpha)\overrightarrow\beta+(\overrightarrow\gamma\cdot\overrightarrow\beta)\overrightarrow\alpha-(\overrightarrow\alpha\cdot\overrightarrow\beta)\overrightarrow\gamma\\
   >&=0\\
   >&=右边
   >\end{aligned}
   >$$

10. 应用 $\rm{Lagrange}$ 恒等式证明：直三棱锥斜面面积的平方等于其他三个直角面面积的平方和。
    
    > 对于直三棱锥 $O-ABC$，令 $\angle{AOB}=\angle{BOC}=\angle{COA}=\frac\pi2$。
    >
    >设 $\overrightarrow\alpha=\overrightarrow{OA}$，$\overrightarrow\beta=\overrightarrow{OB}$，$\overrightarrow\gamma=\overrightarrow{OC}$。
    >
    >则 $S_{AOB}=\dfrac12|\overrightarrow\alpha||\overrightarrow\beta|$，$S_{BOC}=\dfrac12|\overrightarrow\beta||\overrightarrow\gamma|$，$S_{COA}=\dfrac12|\overrightarrow\gamma||\overrightarrow\alpha|$。
    >
    >$$
    >\begin{aligned}
    >S_{AOB}^2+S_{BOC}^2+S_{COA}^2 &=\dfrac14(|\overrightarrow\alpha|^2|\overrightarrow\beta|^2+|\overrightarrow\beta|^2|\overrightarrow\gamma|^2+|\overrightarrow\gamma|^2|\overrightarrow\alpha|^2)\\
    >&=\dfrac14[(\overrightarrow\alpha\cdot\overrightarrow\beta)^2+|\overrightarrow\alpha\times\overrightarrow\beta|^2+(\overrightarrow\beta\cdot\overrightarrow\gamma)^2+|\overrightarrow\beta\times\overrightarrow\gamma|^2+(\overrightarrow\gamma\cdot\overrightarrow\alpha)^2+|\overrightarrow\gamma\times\overrightarrow\alpha|^2]\\
    >&=\dfrac14|\overrightarrow\beta\times\overrightarrow\alpha+\overrightarrow\gamma\times\overrightarrow\alpha+\overrightarrow\beta\times\overrightarrow\gamma|^2\\
    >&=\dfrac14|(\overrightarrow\alpha-\overrightarrow\beta)\times(\overrightarrow\alpha-\overrightarrow\gamma)|^2\\
    >&=S_{ABC}^2
    >\end{aligned}
    >$$
    >得证。
    >

11. 设 $\overrightarrow a,\overrightarrow b,\overrightarrow c$ 不共面，$\overrightarrow a\perp\overrightarrow c$，$\overrightarrow a\cdot \overrightarrow b\not=0$。已知 $\overrightarrow x\cdot \overrightarrow a=\alpha$，$\overrightarrow b\times\overrightarrow x=\overrightarrow c$，求 $\overrightarrow x$。
    
    > 由 $\overrightarrow b\times\overrightarrow x=\overrightarrow c$，可得 $\overrightarrow b\perp\overrightarrow c,\overrightarrow x\perp\overrightarrow c$。
    >
    >又因为 $\overrightarrow a\perp\overrightarrow c$，所以 $\overrightarrow a,\overrightarrow b,\overrightarrow x$ 共面。
12. 设 $P_1,P_2,\dots,P_n$ 为以 $O$ 为中心的圆周上的 $n$ 等分点，求证：$\overrightarrow{OP_1}+\overrightarrow{OP_2}+\dots+\overrightarrow{OP_n}=\overrightarrow0$。
    
      > 以 $O$ 为原点，$OP_n$ 为 $x$ 轴正方向建系。假设 $P_1,P_2,\dots,P_n$ 在圆周上依次逆时针排列。
      >
      > 
      >
      > - 当 $n$ 为偶数时，$\forall i\in[1,\frac{n}2]$，均有 $\overrightarrow{OP_i}+\overrightarrow{OP_{i+\frac n2}}=\overrightarrow0$。
      >
      >     所以 $\sum\limits_{i=1}^n \overrightarrow{OP_i}=\overrightarrow0$。
      > 
      > - 当 $n$ 为奇数时，

13. 设 $\overrightarrow a,\overrightarrow b,\overrightarrow c$ 均为几何向量，判断下列命题是否正确。
    (1).$(\overrightarrow a\cdot \overrightarrow b)^2\le(\overrightarrow a\cdot \overrightarrow a)(\overrightarrow b\cdot \overrightarrow b)$。
    
    > 正确。
    >
    > $(\overrightarrow a\cdot \overrightarrow b)^2=(|\overrightarrow a||\overrightarrow b|\cos \theta)=\cos^2\theta(\overrightarrow a\cdot \overrightarrow a)(\overrightarrow b\cdot \overrightarrow b)\le(\overrightarrow a\cdot \overrightarrow a)(\overrightarrow b\cdot \overrightarrow b)$。
    
    (2).如果 $\overrightarrow a\times \overrightarrow b=\overrightarrow a\times \overrightarrow c$，且 $\overrightarrow a\not=\overrightarrow0$，则 $\overrightarrow b=\overrightarrow c$。
    
    > 错误。
    >
    > 当 $\overrightarrow a=(1,1,0),\overrightarrow b=(0,1,1),\overrightarrow c=(1,2,1)$，满足 $\overrightarrow a\times \overrightarrow b=\overrightarrow a\times \overrightarrow c$，而 $\overrightarrow b\not=\overrightarrow c$。
    
    (3).设 $O$ 为 $A,B$ 连线外一点，若 $\overrightarrow{OC}=\dfrac{\overrightarrow{OA}+\overrightarrow{OB}}{2}$，则 $A,B,C$ 三点共线。
    
    > 正确。
    >
    > 取 $AB$ 中点 $D$，易得 $\overrightarrow{OD}=\dfrac{\overrightarrow{OA}+\overrightarrow{OB}}2$。
    >
    > 所以 $C$ 与 $D$ 重合，即 $C$ 为 $AB$ 中点。
    > 所以 $A,B,C$ 三点共线。
    
    (4).设 $\overrightarrow a+\overrightarrow b+\overrightarrow c=\overrightarrow 0$，则 $\overrightarrow a\times \overrightarrow b=\overrightarrow b\times \overrightarrow c=\overrightarrow c\times\overrightarrow a$。
    
    > 不正确。
    >
    > 设 $\overrightarrow a=(1,0,0),\overrightarrow b=(0,1,0),\overrightarrow c=(-1,-1,0)$。
    >
    > 此时 $\overrightarrow a+\overrightarrow b+\overrightarrow c=\overrightarrow0$，而 $\overrightarrow a\times\overrightarrow b=(0,0,1)\not=\overrightarrow a\times \overrightarrow c=(0,0,-1)$。
    
    (5).若 $\overrightarrow a,\overrightarrow b,\overrightarrow c$ 不共面，则 $\overrightarrow a\times \overrightarrow b,\overrightarrow b\times \overrightarrow c,\overrightarrow c\times\overrightarrow a$ 不共面。
    
    > 正确。
    >
    > 令 $\overrightarrow d=\overrightarrow a\times\overrightarrow b$，$\overrightarrow e=\overrightarrow b\times\overrightarrow c$，$\overrightarrow f=\overrightarrow c\times\overrightarrow a$。
    >
    > 易得 $\overrightarrow d\perp\overrightarrow a,\overrightarrow d\perp\overrightarrow b,\overrightarrow e\perp\overrightarrow b,\overrightarrow e\perp\overrightarrow c,\overrightarrow f\perp\overrightarrow c,\overrightarrow f\perp\overrightarrow a$。
    >
    > 若 $\overrightarrow d,\overrightarrow e,\overrightarrow f$ 共面，令此面为 $\pi$。
    >
    > 由 $\overrightarrow a\perp\overrightarrow d,\overrightarrow a\perp\overrightarrow f$，可得 $\overrightarrow a\perp \pi$。
    >
    > 同理，$\overrightarrow b\perp\pi,\overrightarrow c\perp\pi$。
    >
    > 所以 $\overrightarrow a\parallel\overrightarrow b\parallel\overrightarrow c$，与假设矛盾。
    >
    > 所以 $\overrightarrow d,\overrightarrow e,\overrightarrow f$ 不共面。
