# Why the token polynomial admits a small correction

The [exact-return construction](diagonal-return.md) must make a failure polynomial vanish at all the zeros of the token polynomial. Two properties make this affordable. The zeros stay away from a fixed arc around $`1`$, where a smoothing kernel concentrates. At each zero, the derivative of the signed overlap polynomial has the same exponential scale as the total absolute overlap. This controls the size of the correction even when the copy count is odd.

## The token and its overlaps

For $`n`$ signals and reference charges $`0,\ldots,n`$, take

```math
\begin{aligned}
w_j&=\frac{\binom{n+j}{n}\binom{2n-j}{n}}{\binom{3n+1}{n}},\\
W(z)&=\sum_{j=0}^n w_jz^j,\qquad d(z)=(1-z)^n W(z).
\end{aligned}
```

The binomial series for $`(1-t)^{-2n-2}`$ gives $`W(1)=1`$. Write $`d_j=[z^j]d(z)`$ and $`A=\sum_{j=0}^{2n}|d_j|`$. The signed overlap in total charge $`j`$ is $`2^{-n}d_j`$. Reflection gives $`d_{2n-j}=(-1)^n d_j`$.

## The roots are separated on the unit circle

For fixed $`n`$ define $`C_j^{n+1}(u)`$ as the coefficient of $`t^j`$ in $`(1-2tu+t^2)^{-n-1}`$. At $`u=\cos x`$, expanding the factors with $`e^{ix}`$ and $`e^{-ix}`$ gives

```math
\binom{3n+1}{n} e^{-inx} W(e^{2ix})=C_n^{n+1}(\cos x).
```

These Gegenbauer polynomials have degree $`j`$. Differentiating the generating function gives the equation for $`f=C_j^{n+1}`$,

```math
\big((1-u^2)^{n+3/2}f'\big)'
=-j(j+2n+2)(1-u^2)^{n+1/2} f.
```

Integration by parts has zero boundary term. Distinct degrees are orthogonal on $`(-1,1)`$ with weight $`(1-u^2)^{n+1/2}`$. If $`C_n^{n+1}`$ had fewer than $`n`$ sign changes there, multiplying by the linear factors at all its sign changes would give a nonzero integral, contradicting orthogonality. All $`n`$ roots are therefore simple and interior. The corresponding roots $`\zeta=e^{2ix}`$ of $`W`$ are simple and have modulus one.

Put $`y(x)=(\sin x)^{n+1}C_n^{n+1}(\cos x)`$. Substitution gives

```math
y''+Qy=0,\qquad Q=(2n+1)^2-n(n+1)\csc^2x .
```

Near zero, $`y`$ is positive and increasing. It remains convex while $`Q\le0`$ up to the first turning point $`x_0=\arcsin(\sqrt{n(n+1)}/(2n+1))`$. Reflection gives the same exclusion near $`\pi`$. Thus every root satisfies $`|\arg\zeta|\ge\pi/3-o(1)`$.

Between consecutive zeros of $`y`$ at distance $`l`$, integration by parts and the Dirichlet Poincaré inequality give

```math
(\pi/l)^2\int y^2\le\int (y')^2=\int Qy^2
\le (2n+1)^2\int y^2 .
```

Hence the angular separation of the roots of $`W`$ is at least a positive constant times $`1/n`$, including the gap across angle zero.

## Uniform logarithmic estimates

Let $`\mu_n`$ assign mass $`1/n`$ to each root. Any subsequential weak limit $`\mu`$ has bounded density in the angle by separation. For $`|z|\lt1`$ define

```math
F(z)=\int\log(1-z/\zeta)\,d\mu(\zeta),
```

taking the analytic logarithm zero at the origin. Along the subsequence, $`F_n=n^{-1}\log(W/w_0)`$ and its derivatives converge locally uniformly to $`F`$ and its derivatives by the root factorization. The consecutive ratios of $`w_j`$ give

```math
z(1-z)W''-(2n+2z)W'+n(n+1)W=0 .
```

Divide by $`n^2W`$ and use $`W''/(n^2W)=(F_n')^2+F_n''/n`$. The limiting equation and its solution regular at zero are

```math
\begin{aligned}
z(1-z)(F')^2-2F'+1&=0,\\
F'(z)&=\frac{1}{1+\sqrt{1-z+z^2}} .
\end{aligned}
```

This determines the Taylor coefficients of $`F`$, hence all Fourier moments of the real probability measure $`\mu`$. Every subsequence has the same weak limit.

Write $`U=\Re F`$, extended continuously to the closed disk by the integral of $`\log|1-z/\zeta|`$. The estimates needed for division are

```math
\begin{aligned}
|W(z)|&\le w_0 e^{nU(z)+o(n)} &&(|z|\le1),\\
|W(z)|&= w_0 e^{nU(z)+o(n)} &&(|z|\le1-1/n),\\
|W'(\zeta)|&= w_0 e^{nU(\zeta)+o(n)} &&(W(\zeta)=0).
\end{aligned}
```

All errors are uniform on the indicated sets. To prove this, truncate the logarithm below $`\log\eta`$ for $`0\lt\eta\lt1/4`$. The resulting integrals converge uniformly in $`z`$ by compactness and uniform continuity. The truncation error is the integral from zero to $`\eta`$ of the mass in a disk of radius $`s`$ about $`z`$, against $`ds/s`$. For the limit measure this is $`O(\eta)`$, proving continuity as well.

For $`\mu_n`$ the disk mass is $`O(s+1/n)`$. It vanishes below a constant times $`1/n`$ when $`|z|\le1-1/n`$, or at a root after removing that root from the product to evaluate the derivative. Thus the error in those two cases is $`O(\eta+(\log n)/n)`$. Omitting one truncated term costs at most $`|\log\eta|/n`$. First take $`n`$ large and then $`\eta`$ small. On the whole disk the truncation alone gives the upper bound.

## Angular extrema and coefficient bounds

Set $`V(z)=U(z)+\log|1-z|`$ with $`V(1)=-\infty`$. For $`|z|\lt1`$ put

```math
t=\frac{1+z}{2(1-z)},\qquad s=\sqrt{3/4+t^2}
```

with $`\Re s>0`$. The formula for $`F'`$ gives

```math
zF'=1/2+t-s,\qquad z(F+\log(1-z))'=1-s .
```

In the upper half of the disk $`\Re t,\Im t>0`$. Adding a positive real constant to $`t^2`$ strictly increases the real part of its principal square root. Thus $`\Re s>\Re t`$, and comparing imaginary parts of the squares gives $`0\lt\Im s\lt\Im t`$. The angular derivative of $`\Re H`$ is $`-\Im(zH')`$ for analytic $`H`$. On every circle of radius $`0\lt r\lt1`$, $`U`$ therefore decreases strictly from angle zero to $`\pi`$, while $`V`$ increases strictly.

On the unit circle, $`t=i\cot(\theta/2)/2`$. The radial limit of $`s`$ is positive imaginary for $`0\lt\theta\lt\pi/3`$ and real nonnegative for $`\pi/3\le\theta\le\pi`$. The derivative formulas extend on each open arc. Thus $`U`$ still decreases strictly, and $`V`$ increases up to $`\pi/3`$ and then stays constant. Conjugation supplies the lower half-circle. In particular, uniformly on $`r_0\le r\le1`$ for every fixed $`r_0>0`$,

- $`U(z)-U(-r)`$ has a positive lower bound outside any fixed angular neighborhood of the negative ray.
- $`V(-r)-V(z)`$ has a positive lower bound for arguments in any closed subinterval of $`(-\pi/3,\pi/3)`$.

Put $`g(r)=V(-r)`$ and $`M(r)=w_0e^{ng(r)}`$. The estimates above give

```math
\begin{aligned}
|d(z)|&\le w_0 e^{nV(z)+o(n)},\\
|d_j|r^j&\le M(r)e^{o(n)}\quad (0\lt r\le1),\\
A&=M(1)e^{o(n)},\\
|d'(\zeta)|&=M(1)e^{o(n)}\quad(W(\zeta)=0).
\end{aligned}
```

The second line follows by Cauchy's coefficient estimate. For the third, sum at radius one for the upper bound and use $`A\ge|d(-1+1/n)|`$ for the lower bound. Evaluating just inside the circle also covers odd $`n`$, when $`W(-1)=0`$. The last line follows from $`d'(\zeta)=(1-\zeta)^nW'(\zeta)`$ and the constancy of $`V`$ on the limiting root arc.

## Small alternating tails

Define $`a=1-\sqrt3/2`$. For $`0\lt r\lt1`$ the radial derivative is

```math
\frac{dg}{d\log r}
=1-\sqrt{\frac34+\left(\frac{1-r}{2(1+r)}\right)^2}.
```

It is positive, strictly below $`a`$ and tends to $`a`$ as $`r\uparrow1`$. Also $`g(0)=0`$. For any fixed $`0\lt\epsilon\lt a`$, choose $`r\lt1`$ close enough to one that $`g(1)-g(r)>(a-\epsilon)(-\log r)`$. The coefficient bound then gives $`|d_j|\le Ae^{-cn}`$ for $`j\le(a-\epsilon)n`$ and a constant $`c>0`$ for large $`n`$.

We also need the signs in that interval. Substituting $`W=(1-z)^{-n}d`$ into the differential equation for $`W`$ and comparing coefficients gives, for $`A_j=(j+1)(2n-j)`$ and $`A_{-1}=0`$,

```math
\begin{aligned}
A_j(d_{j+1}-d_j)+A_{j-1}(d_{j-1}-d_j)
=-n(n+1)d_j .
\end{aligned}
```

Writing $`h_j=(-1)^j d_j`$ gives

```math
\begin{aligned}
A_j(h_{j+1}-h_j)
&=[n(n+1)-2(A_j+A_{j-1})]h_j\\
&\quad +A_{j-1}(h_j-h_{j-1}).
\end{aligned}
```

The bracket is positive throughout the left interval for large $`n`$ because $`4a(2-a)=1`$. Starting from $`h_0=w_0>0`$, induction shows $`h_j`$ is positive and increasing there. In particular $`\sum_{i=0}^j|d_i|\le(j+1)|d_j|`$. Reflection gives the right tail. These bounds let the [return receiver](diagonal-return.md) correct all root values without spending more failure mass than the tiny end sectors allow.

[Charge-transfer program](receiver.md) · [Diagonal return theorem](diagonal-return.md)
