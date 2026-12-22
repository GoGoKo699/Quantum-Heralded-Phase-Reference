# Exact return when the signal count equals the charge span

Set $`n=k=N`$ in the [aligned model](model.md). A batch carries one sign in $`n`$ equatorial qubits. The pure reference has charges $`0,\ldots,n`$ and the same unknown phase. A charge-conserving receiver must never give a wrong label. It may consume the reference on abstention.

Let $`D_n`$ and $`R_n`$ be the minimum probabilities of abstention with a disposable reference and with exact return on either conclusive label, respectively. Optimize the token separately under each rule. A random signal parity flip with label exchange makes the equal-prior and worst-sign optima agree.

**The cost of exact return is bounded by a constant factor.** For both even and odd batches,

```math
\begin{aligned}
D_n,\ R_n &\in \Theta\!\left(\sqrt n\left(\frac{2}{3\sqrt3}\right)^n\right),\\
1\le\liminf_{n\to\infty}\frac{R_n}{D_n}
&\le\limsup_{n\to\infty}\frac{R_n}{D_n}\le24\sqrt2 .
\end{aligned}
```

The [disposable theorem in Finite Phase Reference Tradeoff](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff/blob/main/science/diagonal.md) supplies a lower bound for all tokens and a particular token with a matching order of failure. Here we construct a coherent receiver for that token. The [fixed-copy parity law](parity-law.md) alone does not control this limit.

## One shift law for all charges

Choose weights $`w_j`$ and form the polynomials

```math
\begin{aligned}
w_j&=\frac{\binom{n+j}{n}\binom{2n-j}{n}}{\binom{3n+1}{n}},\\
W(z)&=\sum_{j=0}^n w_j z^j,\qquad d(z)=(1-z)^n W(z).
\end{aligned}
```

Subscripts denote polynomial coefficients. For either input sign the probability of total charge $`j`$ is $`2^{-n}[z^j](1+z)^nW(z)`$ and the signed overlap in that sector is $`2^{-n}d_j`$. In a disposable measurement the least failure contribution there is $`2^{-n}|d_j|`$. Put $`A=\sum_{j=0}^{2n}|d_j|`$.

Exact return forces the same mass $`p_\ell`$ for a given transfer $`\ell`$ across the whole output orbit. In the [charge-transfer program](receiver.md#the-finite-optimization), the success contribution at charge $`j`$ is $`\sum_\ell p_\ell w_{j-\ell}`$. Thus the failure polynomial before division by $`2^n`$ must factor as

```math
R=WH,\qquad H(z)=(1+z)^n-2^n\sum_{\ell=1}^{n-1}p_\ell z^\ell .
```

It suffices to construct a real polynomial $`R`$ of degree at most $`2n`$ meeting the following conditions for any fixed $`\rho>6`$ and sufficiently large $`n`$.

```math
\begin{aligned}
[z^j]R &\ge |d_j|,\qquad R(1)\le(\rho+o(1))A,\\
W&\mid R,\qquad H=R/W,\\
H_0&=H_n=1,\qquad H_\ell\le\binom n\ell .
\end{aligned}
```

The quotient $`H`$ may have negative coefficients. Its upper bounds ensure the success masses are nonnegative. The construction smooths the absolute overlaps so that the polynomial is already tiny at the roots of $`W`$. Exact interpolation enforces divisibility. The remaining task is to show that division leaves the probabilities physical.

## The estimates used below

The [token polynomial analysis](token-polynomial.md) proves the following facts. Write $`a=1-\sqrt3/2`$. Throughout, $`e^{-cn}`$ denotes an exponential gain for some fixed $`c>0`$ that may decrease from line to line. Polynomial factors and $`e^{o(n)}`$ can be absorbed into such a gain.

- The roots $`\zeta`$ of $`W`$ are simple, have modulus one and satisfy $`|\arg\zeta|\ge\pi/3-o(1)`$. Uniformly there, $`|d'(\zeta)|=Ae^{o(n)}`$.
- Up to $`j\le b'n`$ for any fixed $`0\lt b'\lt a`$, the sequence $`(-1)^jd_j`$ is positive, increasing and bounded by $`Ae^{-cn}`$. Also $`d_{2n-j}=(-1)^n d_j`$.
- Write $`U`$ for the limiting logarithm of $`|W/w_0|`$ divided by $`n`$ inside the disk and extended continuously to its boundary. Put $`V(z)=U(z)+\log|1-z|`$, $`g(r)=V(-r)`$ and $`M(r)=w_0e^{ng(r)}`$. Then $`A=M(1)e^{o(n)}`$, $`g(0)=0`$ and $`0\lt dg/d\log r\lt a`$ for $`0\lt r\lt1`$.
- On $`|z|=r\le1`$, $`U`$ is minimized and $`V`$ maximized at $`-r`$. Uniformly for radii bounded away from zero, $`U`$ exceeds its minimum by a positive constant outside any fixed angular neighborhood of the negative ray. On any closed angular interval inside $`(-\pi/3,\pi/3)`$, $`V`$ falls below its maximum by a positive constant.

The quantitative bounds are uniform in the following ranges.

```math
\begin{aligned}
|d_j|r^j&\le M(r)e^{o(n)} &&(0\lt r\le1),\\
|d(z)|&\le w_0e^{nV(z)+o(n)} &&(|z|\le1),\\
|W(z)|&=w_0e^{nU(z)+o(n)} &&(|z|\le1-1/n).
\end{aligned}
```

## Building a positive envelope

**The two ends.** Choose $`0\lt b\lt b'\lt a`$ with

```math
b>\sup_{0\lt r\le1/2}\frac{g(1)-g(r)}{-\log r}.
```

This is possible because the derivative in $`\log r`$ is strictly below $`a`$ for $`r\lt1`$ and the ratio tends to zero at the origin. Let $`L=\lfloor bn\rfloor`$, $`m=\lfloor(b'-b)n\rfloor`$ and $`X\sim\mathrm{Bin}(m,1/2)`$. Use a gradual cutoff $`f_j=\Pr(L+X\ge j)`$ for $`j\ge0`$, and put

```math
E(z)=2\sum_{j=0}^{L+m}f_j(-1)^j d_jz^j-w_0 .
```

The two ends $`E(z)+z^{2n}E(1/z)`$ have nonnegative coefficients with sum at most $`Ae^{-cn}`$. Their coefficients equal $`|d_j|`$ at both endpoints and $`2|d_j|`$ for $`1\le\min(j,2n-j)\le L`$. This leaves room for small corrections everywhere except the endpoints themselves.

**The middle.** Write $`S_j=\sum_{i=0}^{\min(j,2n-j)}|d_i|`$ and put

```math
C_j=\begin{cases}
|d_j|+S_j/n^2 & L\le j\le2n-L,\\
0 & \text{otherwise}.
\end{cases}
```

For small fixed $`0\lt\delta\lt b/2`$ to be specified below, let $`h=\lfloor\delta n\rfloor`$. Convolve $`C`$ with a kernel supported on $`-h,\ldots,h`$,

```math
K_u=\left(\frac{\sin(\pi u/\rho)}{\pi u/\rho}\right)^2
\frac{\binom{2h}{h+u}}{\binom{2h}{h}},\qquad K_0=1 .
```

Write $`K(z)=\sum_u K_u z^u`$. Its coefficients are nonnegative and $`K(1)\le\rho`$. In fact the squared sine ratio equals $`\mathbb E e^{\mathrm{i}uY}`$ where $`Y`$ is the sum of two independent uniforms on $`[-\pi/\rho,\pi/\rho]`$ and $`u`$ is an integer. The corresponding triangular density at zero is $`\rho/(2\pi)`$. Evaluating its absolutely convergent Fourier series there shows that the sum of the squared ratios over all integers is $`\rho`$. The binomial factor is at most one.

Our preliminary envelope is

```math
R^{(0)}(z)=E(z)+z^{2n}E(1/z)+K(z)C(z).
```

Since $`h\lt L`$, the middle term $`KC`$ leaves both endpoints untouched. This is a real polynomial satisfying $`z^{2n}R^{(0)}(1/z)=R^{(0)}(z)`$. Its mass is at most $`(\rho+o(1))A`$ because $`C(1)\le(1+O(1/n))A`$. At every interior index its excess over $`|d_j|`$ is at least $`S_j/n^2`$. In the middle this follows from $`K_0=1`$, and near the ends it follows from $`S_j\le(j+1)|d_j|`$ on the left and reflection on the right.

## Estimates before division

Two estimates serve different purposes. The first bounds the size of the interpolation correction. The second controls the coefficients of the quotient away from the ends. For fixed sufficiently small $`r_0>0`$ we claim

```math
\begin{aligned}
|R^{(0)}(\zeta)|&\le Ae^{-cn} &&(W(\zeta)=0),\\
|R^{(0)}(z)/W(z)|&\le (1+r)^n e^{-cn}
&&(r_0\le |z|=r\le1-1/n).
\end{aligned}
```

**At the roots.** The two ends already have exponentially small mass. Expanding the binomial gives

```math
K(z)=\frac{\mathbb E\big(2+ze^{\mathrm{i}Y}
 +z^{-1}e^{-\mathrm{i}Y}\big)^h}{\binom{2h}{h}} .
```

For $`z=re^{\mathrm{i}\theta}`$ the modulus of the base inside the expectation, divided by four, is

```math
\frac{r+r^{-1}+2\cos(\theta+Y)}{4}.
```

At each root this is uniformly below one for all large $`n`$, since $`|Y|\le2\pi/\rho\lt\pi/3`$ and the root angles have magnitude at least $`\pi/3-o(1)`$. The bound $`4^h/\binom{2h}{h}\le2h+1`$ gives the first estimate.

**Inside the disk.** Compare the numerator to $`M(r)=w_0 e^{nU(-r)}(1+r)^n`$. Near the negative ray we need an exponential gain relative to $`M(r)`$. Away from it the denominator gains the factor $`\exp(n(U(z)-U(-r))+o(n))`$ relative to $`w_0 e^{nU(-r)}`$, so it can absorb a sufficiently small exponential loss.

For $`r_0\le r\le1/2`$ we have

```math
|K(z)C(z)|\le \rho r^{L-h}(1+O(1/n))A .
```

This is exponentially small relative to $`M(r)`$ by taking $`\delta`$ below the strict gap in the definition of $`b`$. For $`1/2\le r\le1`$ the coefficient bound gives $`|C(z)|\le M(r)e^{o(n)}`$, since every term of $`S_j`$ has index at most $`j`$. Fix an angular half-width $`0\lt\alpha\lt\min(\pi/6,\pi/3-2\pi/\rho)`$. Within this angle of the negative ray the displayed modulus ratio is uniformly below one, giving $`|K(z)|\le e^{-cn}`$. Outside this angle $`|K(z)|\le\rho e^{\delta n\log2}`$. Take $`\delta`$ small enough that $`\delta\log2`$ is below the uniform gap in $`U`$ there for $`1/2\le r\le1`$.

The reflected end has modulus at most $`Ae^{-cn}r^n\le M(r)e^{-c'n}`$, since $`dg/d\log r\lt1`$. On the left the coefficient bound gives $`|E(z)|\le M(r)e^{o(n)}`$. To get the gain near the negative ray, extend $`f`$ to all integers by convolving the indicator of $`[-2n,L]`$ with the probability vector of $`X`$. This agrees with $`f_j`$ for $`j\ge0`$. Its Fourier series $`F(u)=\sum_j f_j e^{\mathrm{i}ju}`$ satisfies

```math
|F(u)|\le(3n+1)|\cos(u/2)|^m .
```

Fourier inversion gives

```math
E(z)=2\int_{-\pi}^{\pi} F(u)d(-ze^{-\mathrm{i}u})
\,\frac{du}{2\pi}-w_0.
```

For $`|u|\le\pi/12`$ and $`z`$ within angle $`\alpha`$ of the negative ray, the argument of $`-ze^{-\mathrm{i}u}`$ stays in a closed subinterval of $`(-\pi/3,\pi/3)`$. The gap in $`V`$ gives the gain. For larger $`|u|`$ use the Fourier bound and the maximum of $`V`$ on the circle. Finally $`w_0=M(r)e^{-ng(r)}`$ with $`g(r)\ge g(r_0)>0`$. This proves the second estimate.

## Exact interpolation

For the simple roots $`\zeta`$ of $`W`$ use the interpolation formula

```math
\begin{aligned}
B_\zeta(z)&=\frac{z\,d(z)}{(1-z)^2(z-\zeta)},\\
J(z)&=\sum_{\zeta}
\frac{R^{(0)}(\zeta)}{d'(\zeta)}
\frac{(1-\zeta)^2}{\zeta}B_\zeta(z).
\end{aligned}
```

For $`n\ge2`$ each $`B_\zeta`$ is a polynomial of degree $`2n-2`$ with zero constant coefficient. It vanishes at the other roots, and $`J(\zeta)=R^{(0)}(\zeta)`$ exactly. The multipliers of $`B_\zeta`$ are exponentially small by the root and derivative estimates. Conjugation makes $`J`$ real.

For $`j\le n`$, expanding $`1/(1-z)^2`$ and $`1/(z-\zeta)`$ about zero bounds the absolute coefficient of $`B_\zeta`$ by $`(n+1)^2 S_j`$. Reflection of order $`2n`$ gives

```math
z^{2n}B_\zeta(1/z)
=\frac{(-1)^n z^2d(z)}{(1-z)^2(1-\zeta z)},
```

which gives the same bound from the right. Summing over the roots and absorbing polynomial factors yields $`|J_j|\le e^{-cn}S_j`$ throughout. Both endpoints are zero. Put

```math
R(z)=R^{(0)}(z)-\tfrac12\big(J(z)+z^{2n}J(1/z)\big).
```

Since $`W`$ is reciprocal, $`R`$ is divisible by $`W`$. It retains the two endpoints, dominates $`|d_j|`$ coefficientwise and has mass at most $`(\rho+o(1))A`$. The local margin $`S_j/n^2`$ matters here because an error small compared with $`A`$ alone could overwhelm a very small end coefficient.

## Why the shift masses are nonnegative

The quotient $`H=R/W`$ is reciprocal of order $`n`$. The endpoints equal one because $`[z^0]R=[z^{2n}]R=w_0=w_n`$. It remains to bound $`H_\ell`$ for $`1\le\ell\le n/2`$.

**Away from the ends.** On $`|z|=r\le1-1/n`$ both $`J(z)/W(z)`$ and $`z^{2n}J(1/z)/W(z)`$ have modulus at most $`(1+r)^ne^{-cn}`$. Indeed, in the two basis formulas division cancels $`W`$, leaving a power $`(1-z)^{n-2}`$ and denominators of modulus at least $`1/n`$. For coefficient $`\ell`$ use Cauchy's estimate on

```math
r=\min\!\left(\frac{\ell}{n-\ell},1-\frac1n\right).
```

The ratio $`(1+r)^nr^{-\ell}/\binom n\ell`$ is $`O(n)`$. Before capping the radius its reciprocal is a mode probability for a binomial with mean $`\ell`$, at least $`1/(n+1)`$. The cap changes this by at most a constant factor. Thus both corrections are exponentially small relative to $`\binom n\ell`$. For any fixed small $`\kappa>0`$, the same holds for $`R^{(0)}/W`$ on $`\kappa n\le\ell\le n/2`$ by the second estimate above with $`r_0=\kappa`$.

**Near the ends.** Take $`0\lt\kappa\lt b/3`$ sufficiently small. For $`1\le\ell\le\kappa n`$ the coefficients of $`R^{(0)}/W`$ through degree $`\ell`$ are those of $`2G_1-G_2`$, where

```math
G_1(z)=(1+z)^n\frac{W(-z)}{W(z)},\qquad
G_2(z)=\frac{w_0}{W(z)} .
```

Indeed $`f_j=1`$ through that range and $`KC`$ starts at degree $`L-h`$. The unit roots and $`w_1/w_0=(n+1)/2`$ give the uniform logarithm expansions on $`|z|=r\le1/2`$,

```math
\begin{aligned}
\log G_1(z)&=-z+O(nr^2),\\
\log G_2(z)&=-(n+1)z/2+O(nr^2).
\end{aligned}
```

At $`r=2\ell/n`$ each modulus is bounded by $`e^{1.1\ell}`$ for sufficiently small $`\kappa`$ and large $`n`$. Applying Cauchy's estimate, $`\binom n\ell\ge n^\ell(1-\kappa)^\ell/\ell!`$ and Stirling's formula gives

```math
\frac{|[z^\ell](2G_1-G_2)|}{\binom n\ell}
= O(\sqrt{\ell})\left(\frac{e^{0.1}}{2(1-\kappa)}\right)^\ell .
```

This is uniformly small for large $`\ell`$. For the remaining fixed positive indices substitute $`z=u/n`$. The two functions converge locally uniformly to $`1`$ and $`e^{-u/2}`$, so the signed coefficient divided by $`\binom n\ell`$ tends to $`-(-1/2)^\ell`$. Consequently $`H_\ell\lt\binom n\ell`$ at all interior indices for sufficiently large $`n`$.

## Implementing the receiver and bounding the ratio

Take $`p_\ell=2^{-n}(\binom n\ell-H_\ell)`$. In total charge $`j`$ the two sign vectors have a Gram matrix with smaller eigenvalue $`2^{-n}([z^j](1+z)^nW-|d_j|)`$. The prescribed conclusive output for sign $`s`$ is

```math
\bigoplus_{\ell=1}^{n-1}\sqrt{p_\ell w_{j-\ell}}\,
|j-\ell\rangle|\ell\rangle_{\mathrm{env}}|s\rangle_{\mathrm{flag}} .
```

Omit zero terms. Its squared norm is at most that smaller eigenvalue by the majorant inequality. The orthogonal sign flags therefore give a contraction, completed by a failure branch to the [conserving isometry](receiver.md#the-finite-optimization). Reassemble the sectors with phases $`e^{\mathrm{i}j\phi}`$. Each transfer gives $`\sqrt{p_\ell}e^{\mathrm{i}\ell\phi}`$ times the original reference. Only the transfer and sign may be recorded in this realization. Recording the input charge would generally destroy the returned coherence.

For an actual finite instance one can use the same weights and solve the fixed-profile linear program directly. The proof bounds its optimal failure from above by $`2^{-n}R(1)`$ for large $`n`$. It requires no finite-precision implementation of the root corrections.

Put $`s_n=2^{-n}\sqrt{\binom{2n}{n}/\binom{3n+1}{n}}`$. The disposable theorem gives a lower bound for every profile and $`2^{-n}A\le\sqrt{2n+1}\,s_n`$ for this one. Thus

```math
\frac{\sqrt n}{4+o(1)}s_n
\le D_n\le R_n\le(\rho+o(1))\sqrt{2n+1}\,s_n .
```

Stirling's formula gives the stated common order. Take a limit superior at fixed $`\rho>6`$ and then the infimum over $`\rho`$ to get $`24\sqrt2`$. Every finite $`D_n`$ is positive because $`(1-z)^nW(z)`$ cannot vanish identically for any normalized token, and the simplex is compact. This bounds the entire ratio sequence. Its sharp limiting behavior remains open.

[Model](model.md) · [Receiver](receiver.md) · [Token polynomial estimates](token-polynomial.md) · [Fixed-copy parity law](parity-law.md)
