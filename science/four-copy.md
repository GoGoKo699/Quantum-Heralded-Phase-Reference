# Four copies and five reference levels

With four signals and reference charges $`0,\ldots,4`$, the minimum zero-error failure is $`D_4=1/21`$ if the reference can be discarded. Returning the same pure reference on either label raises the optimum to

```math
R_4=1-\frac{2T+B}{8}=0.063670654094383159\ldots
```

The [optimal construction](#optimal-construction) specifies $`T,B`$ exactly. The failure ratio is about $`1.33708`$. The optimum uses symmetric weights and shifts, even when the optimization allows unequal shifts, asymmetric profiles and missing charges.

## Two convolution tests

The [receiver theorem](receiver.md#the-finite-optimization) balances the two signs by signal parity and relabeling. This gives the same optimum under worst-sign loss and equal priors. Token phases can be absorbed into a charge-preserving basis choice. Write $`w=(u,v,x,y,z)`$ for the normalized token weights and $`p=(0,p_1,p_2,p_3,0)`$ for the success masses, extended by zero. Put

```math
E=(1,0,6,0,1),\qquad O=(0,4,0,4,0).
```

The even and odd signal components in sector $`j`$ have squared norms $`(w*E)_j/16`$ and $`(w*O)_j/16`$, with $`*`$ denoting convolution. The disposable failure for this token is $`\|w*(E-O)\|_1/16`$. Exact return with nonnegative shifts of total success $`p_1+p_2+p_3`$ is possible exactly when both residual vectors are componentwise nonnegative,

```math
w*(E-8p)\ge0,\qquad w*(O-8p)\ge0.
```

For a fixed token the tests are linear in the shifts. Optimizing both together involves products. Averaging a profile and its reflection while also averaging the shifts could introduce new cross terms.

## Why the choice of token matters

The [disposable optimization](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff/blob/main/science/diagonal.md) has a short certificate here. For $`w=(9,20,26,20,9)/84`$,

```math
84w*(E-O)=(9,-16,0,0,14,0,0,-16,9).
```

Every length-five window of $`(21,-21,-11,11,21,11,-11,-21,21)/21`$ has inner product $`16/21`$ with $`E-O`$. Testing any profile against this vector of maximum absolute entry one gives failure at least $`1/21`$. Equality forces the overlap to vanish at indices $`2,3,5,6`$. The four linear equations in this order and normalization have determinant $`1176`$, proving uniqueness.

**Exact return with this fixed token.** Its symmetry lets us average only the shifts with their reflection. Write $`8(p_1,p_2,p_3)=(t,b,t)`$. The even test at index one and the odd test at index four give

```math
t\le20/9,\qquad 26b\le20(8-2t).
```

Maximizing $`2t+b`$ under these bounds gives success at most $`35/39`$. The shifts $`(65,80,65)/234`$ attain it, so fixing this token gives failure $`4/39`$.

**Changing both the token and shifts.** Two rational examples pass both tests.

| Weights $`w`$ | Shifts $`(p_1,p_2,p_3)`$ | Failure |
| --- | --- | --- |
| $`(3,8,10,8,3)/32`$ | $`(5,4,5)/15`$ | $`1/15`$ |
| $`(29,79,101,83,31)/323`$ | $`(130,101,128)/384`$ | $`25/384`$ |

The second example is asymmetric in both choices. Its even and odd residuals, multiplied by $`323\cdot48`$, are

```math
\begin{aligned}
&(1392,22,1,1915,865,2355,21,16,1488),\\
&(0,1798,1969,139,1,3,2181,1984,0).
\end{aligned}
```

It already beats $`1/15`$. The next construction improves both examples.

## Optimal construction

Let $`T`$ be the unique root of the following polynomial between $`2.6850414067213622`$ and $`2.6850414067213623`$,

```math
f(T)=T^4+T^3-19T^2+17T+20=0.
```

Define

```math
B=\frac{2T(4-T)(2T-4)}{T^3-7T+4},\qquad
X=T^2+B-6,\qquad S=2T+B.
```

Here $`B=2.12055195380221\ldots`$ and $`7.49\lt S\lt7.5`$. Use the following weights and shifts in the [coherent receiver](receiver.md).

```math
w=\frac{(1,T,X,T,1)}{2+2T+X},\qquad
(p_1,p_2,p_3)=\frac{(T,B,T)}8.
```

The first two nontrivial even constraints hold with equality because $`8p_1=8p_3=T`$ and $`X=T^2+B-6`$. To see why the middle three odd constraints are tight, substitute for $`B,X`$ and reduce modulo $`f(T)`$ to obtain

```math
BX=2T(4-T),\qquad
B(BT-(4-T))=2T(4-T)^2.
```

The second identity gives $`BT=(4-T)(X+1)`$ by the first. The even residual vanishes at indices $`1,2,6,7`$ and the odd residual at $`0,3,4,5,8`$. All other entries are positive, as checked by the [exact sign test](#exact-polynomial-signs). The resulting success is $`S/8`$.

## Bounding all profiles

It suffices to analyze feasible points at success **exactly** $`S/8`$. Any better point could be scaled down to this value by decreasing all three masses in the same proportion. We will prove that every point at this value saturates the middle odd inequality with strictly positive interior weights. Such saturation is impossible after scaling down.

Write

```math
8(p_1,p_2,p_3)=(a,b,c)=(t+d,S-2t,t-d).
```

Simultaneously reversing weights and shifts preserves feasibility, so take $`d\ge0`$. No averaging is involved. Set

```math
\begin{aligned}
\alpha&=4-a,\quad \gamma=4-c,\quad A=4-t,\\
K&=6-b,\qquad \Delta=8-S.
\end{aligned}
```

### Restricting the shifts

After dropping the initial zero, the odd residual has generating polynomial

```math
(u+vr+xr^2+yr^3+zr^4)(\alpha-br+\gamma r^2).
```

It has nonnegative coefficients and value $`\Delta\gt0`$ at one. Its first and last occupied terms force $`\alpha,\gamma\ge0`$. If $`b\gt0`$, a vanishing endpoint of the quadratic would give a negative first or last occupied term. Both endpoints are therefore positive. There is no positive real root. The roots of the quadratic must be nonreal, since their product and sum are positive.

Every root of a nonzero polynomial of degree at most six with nonnegative coefficients has absolute argument at least $`\pi/6`$ if it is nonzero. Indeed, when $`|\theta|\lt\pi/6`$, rotating the terms by $`-3\theta`$ gives each nonzero term positive real part. For the quadratic the cosine of the root angle is $`b/(2\sqrt{\alpha\gamma})`$. Hence $`b^2\le3\alpha\gamma`$, which also holds for $`b=0`$. Substituting $`b=2A-\Delta`$ gives

```math
(A-2\Delta)^2+3d^2\le3\Delta^2.
```

Since $`1/2\lt\Delta\lt51/100`$, this forces $`2\lt t\lt15/4`$ and $`0\le d\lt51/100`$. In particular $`a,c,K`$ are positive.

### Eliminating the weights

Use the even residual at indices $`1,2,3,7,6`$ and the odd residual at $`3,5,4`$,

```math
\begin{aligned}
v&\ge au,& x&\ge av-Ku,\\
y&\ge cz,& x&\ge cy-Kz,\\
y+Kv&\ge ax+cu,\\
bv&\le\alpha x+\gamma u,& by&\le\gamma x+\alpha z,\\
bx&\le\gamma v+\alpha y.
\end{aligned}
```

**Low range, $`2\le t\lt T`$.** Using $`u\le v/a`$ and $`z\le y/c`$ in the first two odd bounds gives

```math
v\le\frac{\alpha ax}{ba-\gamma},\qquad
y\le\frac{\gamma cx}{bc-\alpha}.
```

Both denominators are positive because $`b\gt2.12`$, $`a,c\gt1.49`$ and $`\alpha,\gamma\lt2.51`$. Thus $`x\gt0`$ or every weight would vanish. The middle odd bound implies

```math
b\le\alpha\gamma
\left(\frac{a}{ba-\gamma}+\frac{c}{bc-\alpha}\right)
\le\frac{2A^2t}{bt-A}.
```

For the second inequality write $`r=bt-A`$ and $`h=b-1`$. The parenthesis is $`2(tr-hd^2)/(r^2-h^2d^2)`$, at most $`2t/r`$ since $`h\gt0`$ and $`r-th=t-A\ge0`$. Also $`\alpha\gamma\le A^2`$. This forces $`G=b(bt-A)-2tA^2\le0`$, ruled out by the [polynomial signs](#exact-polynomial-signs) below.

**Bounds for $`t\ge T`$.** Now $`a^2-K`$ and $`c^2-K`$ are positive since $`(t-0.51)^2-(6-S+2t)`$ is positive and increasing here. Substitution of the same bounds on $`u,z`$ into the even inequalities gives

```math
v\le\frac{ax}{a^2-K},\qquad y\le\frac{cx}{c^2-K}.
```

Again $`x\gt0`$ by normalization.

**Middle range, $`T\le t\le31/10`$.** Add $`\gamma(c^2-K)y\le\gamma cx`$ to twice $`(bc-\alpha)y\le\gamma cx`$. The latter follows from the odd bound on $`by`$ and $`z\le y/c`$. We get

```math
Qy\le3\gamma cx,\qquad
Q=\gamma(c^2-K)+2(bc-\alpha).
```

Here $`Q\gt0`$ because $`b\gt1.29`$, $`c\gt2.175`$ and $`\alpha\lt1.315`$. Combining this bound on $`y`$ with the even upper bound on $`v`$ in the middle odd inequality gives

```math
P=[b(a^2-K)-\gamma a]Q-3\alpha\gamma c(a^2-K)\le0.
```

The certificate below allows only $`t=T,d=0`$ with $`P=0`$. At this point $`\alpha,\gamma\gt0`$, so the middle odd bound and both even upper bounds on $`v,y`$ must be tight. Since $`K\gt0`$, equality also requires $`u=v/a`$ and $`z=y/c`$. Normalization forces exactly the [constructed weights](#optimal-construction), with $`v,x,y\gt0`$.

**High range, $`31/10\le t\le15/4`$.** Here $`K^2\gt ac`$ since $`K\gt4.7`$ and $`ac\le t^2`$. Using $`u\ge(av-x)/K`$ and the even upper bound on $`v`$ yields

```math
\begin{aligned}
y&\ge ax-Kv+cu\\
 &\ge(a-c/K)x+(ac/K-K)v\\
 &\ge\frac{a(a^2-K)-Ka+c}{a^2-K}x.
\end{aligned}
```

The even upper bound on $`y`$ then requires

```math
H=[a(a^2-K)-Ka+c](c^2-K)-c(a^2-K)\le0,
```

again ruled out below.

Finally, scaling down a better point would strictly decrease $`ay+bx+cv`$ since all three interior weights at the scaled point are positive. This would make $`ay+bx+cv\le4(v+y)`$ strict, contradicting the required equality. This proves global optimality, including gapped and asymmetric profiles.

## Exact polynomial signs

For each row of the table substitute $`t=L+(U-L)r`$ on the listed interval $`[L,U]`$ and $`d=51s/100`$. For a polynomial of bidegree $`(m,n)`$ in $`r,s`$ with power coefficients $`f_{ij}`$, its tensor Bernstein coefficients are

```math
C_{IJ}=\sum_{\substack{i\le I\\j\le J}}
f_{ij}\frac{\binom I i\binom J j}{\binom m i\binom n j}.
```

On the unit square the binomial theorem expresses the polynomial as a convex combination of these coefficients with weights $`\binom m I r^I(1-r)^{m-I}\binom n J s^J(1-s)^{n-J}`$.

| Polynomial | Interval | Bidegree | Only zero index | All others exceed |
| --- | --- | --- | --- | --- |
| $`G`$ | $`[2,T]`$ | $`(3,0)`$ | $`(3,0)`$ | $`13/20`$ |
| $`P`$ | $`[T,31/10]`$ | $`(6,5)`$ | $`(0,0)`$ | $`59/100`$ |
| $`H`$ | $`[31/10,15/4]`$ | $`(5,5)`$ | None | $`29/10`$ |

Thus $`G`$ can vanish only at $`t=T`$, $`P`$ only at $`t=T,d=0`$, and $`H`$ nowhere in its rectangle. The [exact verifier](../verification/check_four_copy.py) substitutes for $`S`$, clears powers of the positive denominator $`T^3-7T+4`$, reduces modulo $`f(T)`$ and bounds each remaining monomial on the rational isolating interval. It also checks the two residuals for every displayed construction.

[Receiver](receiver.md) · [Equal batch size and span](diagonal-return.md) · [Verification](../verification/README.md)
