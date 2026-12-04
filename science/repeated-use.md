# Repeated use under a persistent phase offset

The [two-copy sine-profile receiver](receiver.md#optimizing-the-two-copy-receiver) returns its reference exactly when the signals and the reference share a phase. With a fixed relative offset, the reference entering the next attempt is the actual post-measurement state from the preceding attempt. This gives a different law from repeating the [single-batch mismatch calculation](phase-mismatch.md#two-copies-and-the-optimal-reference) on a fresh ladder.

Start with one pure reference on charges $`0,\ldots,L-2`$ for $`L\ge3`$. On every attempt two fresh qubits have the same binary sign and the same offset $`\delta`$ from the original reference orientation. The true signs may vary between attempts. Use the same fixed charge-conserving instrument each time and pass its conclusive output directly into the next attempt. Stop on the first abstention. The receiver knows neither the common orientation nor the offset and uses no additional reference. Each attempt costs two signal qubits, including an abstention.

## Exact law for a conclusive record

Index the $`L-1`$ rungs by $`j=1,\ldots,L-1`$, so rung $`j`$ has charge $`j-1`$. Use $`\theta=\pi/L`$, $`p=\cos\theta`$ and $`w_j=\sin(j\theta)/\sum_{i=1}^{L-1}\sin(i\theta)`$. The original reference has components $`c_j=\sqrt{w_j}`$ in the frame of its original orientation. Let $`D=\operatorname{diag}(c_j)`$, $`W=\operatorname{diag}(w_j)`$ and $`V=\operatorname{diag}(e^{\mathrm{i}j\delta})`$. Define $`A`$ as the path adjacency matrix with each nearest-neighbor entry equal to $`1/(2p)`$, and set

```math
B_+=\frac{I+A}{2},\qquad B_-=\frac{A-I}{2}.
```

A report with the true sign is denoted $`+`$, and a report with the opposite sign is denoted $`-`$. These labels describe the analysis of the record. The apparatus records the reported sign alone. After dropping a common scalar of modulus one, the corresponding operators on the retained reference are

```math
K_\pm=\sqrt{p}\,V D^{-1} B_\pm D V^\dagger .
```

To obtain the operators, contract the fixed charge-sector rows of the [receiver](receiver.md#the-finite-optimization) with the two incoming qubits. In the row returning rung $`j`$, the even input terms come from rungs $`j+1`$ and $`j-1`$ at signal charges zero and two. Their template squared norm is $`(w_{j+1}+w_{j-1})/4=pw_j/2`$. The odd input term comes from rung $`j`$ at signal charge one and has squared norm $`w_j/2`$. After removing $`e^{\mathrm{i}\delta}`$, the two even terms have phase factors $`e^{-\mathrm{i}\delta}`$ and $`e^{\mathrm{i}\delta}`$, respectively. Their amplitudes are the off-diagonal entries of the displayed operator. The odd term gives its signed diagonal. A common phase of the original reference conjugates the operators by the charge rotation and contributes one scalar phase per application. It leaves every probability and fidelity below unchanged.

The two operators commute. For any specified length-$`m`$ sequence with $`r`$ wrong labels and no abstention, set

```math
u=V W^{-1} B_+^{m-r}B_-^r W V^\dagger\mathbf{1}.
```

Its **unconditional probability** $`P_{m,r}`$ and the **squared fidelity** $`F_{m,r}`$ to the original reference, conditional on that sequence, are

```math
P_{m,r}=p^m\sum_j w_j|u_j|^2,
\qquad
F_{m,r}=\frac{\bigl|\sum_j w_j u_j\bigr|^2}{\sum_j w_j|u_j|^2}.
```

The output vector has components $`p^{m/2}c_j u_j`$ up to a scalar phase, so its conditional trace distance is $`\sqrt{1-F_{m,r}}`$. The conditional quantities are defined when $`P_{m,r}>0`$. For a fixed true-sign sequence, exactly $`r`$ errors in $`m`$ conclusive reports have probability $`\binom{m}{r}P_{m,r}`$. If the experiment retains just this count, every sequence in the count gives the same pure reference state. All formulas apply pointwise to the true signs because each branch operator depends only on agreement with the sign on its own attempt.

The eigenvectors are $`\sin(kj\theta)`$ for $`1\le k\le L-1`$. The eigenvalues of $`B_\pm`$ are $`(\cos(k\theta)/p\pm1)/2`$. At $`\delta=0`$, the initial vector in this representation is $`w=(w_j)_j`$, the eigenvector with $`Aw=w`$. Therefore $`P_{m,0}=p^m`$, $`F_{m,0}=1`$ and every sequence with a wrong label has probability zero.

## Diffusion on the quadratic reuse scale

Let $`\delta=\alpha/L`$ for fixed real $`\alpha`$, and take integers $`m=m(L)`$ with $`m/L^2\to\tau`$, where $`0<\tau<\infty`$. Define the weight $`\mu(x)=(\pi/2)\sin(\pi x)`$ on $`0<x<1`$ and the Dirichlet sine coefficients

```math
b_k=2\int_0^1 \sin(k\pi y)\sin(\pi y)e^{-\mathrm{i}\alpha y}\,dy .
```

Write

```math
u_\tau(x)=
\frac{e^{\mathrm{i}\alpha x}}{\sin(\pi x)}
\sum_{k=1}^\infty b_k\,e^{-\pi^2(k^2-1)\tau/4}\sin(k\pi x) .
```

The sum before multiplication by $`e^{\mathrm{i}\alpha x}/\sin(\pi x)`$ is the Dirichlet heat evolution of $`\sin(\pi x)e^{-\mathrm{i}\alpha x}`$ with generator $`(\partial_x^2+\pi^2)/4`$. Division by the positive first sine eigenfunction yields the reference-amplitude ratio. Consequently

```math
\begin{aligned}
\lim_{L\to\infty} P_{m,0}
  &=e^{-\pi^2\tau/2}\int_0^1\mu(x)|u_\tau(x)|^2\,dx,\\
\lim_{L\to\infty} F_{m,0}
  &=\frac{\left|\int_0^1\mu(x)u_\tau(x)\,dx\right|^2}
          {\int_0^1\mu(x)|u_\tau(x)|^2\,dx}.
\end{aligned}
```

**Boundary control.** In the discrete sine transform for the all-correct sequence, $`b_{k,L}`$ is the Riemann sum for $`b_k`$ with weights $`2/L`$ and grid $`x_j=j/L`$. Sine orthogonality and Cauchy–Schwarz give $`|b_{k,L}|\le1`$. For $`\lambda_{k,L}=(1+\cos(k\theta)/p)/2`$, one has $`0\le\lambda_{k,L}\le1`$ and

```math
1-\lambda_{k,L}
=\frac{\sin((k+1)\theta/2)\sin((k-1)\theta/2)}{p}
\ge \frac{k^2-1}{L^2}.
```

Here both sine arguments are between zero and $`\pi/2`$. For large $`L`$, this gives $`\lambda_{k,L}^m\le e^{-(k^2-1)\tau/2}`$. At fixed $`k`$, a Taylor expansion gives the displayed limiting decay factor $`e^{-\pi^2(k^2-1)\tau/4}`$. The ratio $`\sin(k\pi x)/\sin(\pi x)`$ extends continuously to the endpoints and is bounded in absolute value by $`k`$. The uniform summable bound on the sine series gives convergence of the discrete amplitude ratios on the entire grid, including the first and last rungs. The weights $`w_j`$ converge in the Riemann sums to $`\mu(x)\,dx`$, and $`p^m\to e^{-\pi^2\tau/2}`$. These facts give both limits.

The limiting survival is positive because heat evolution has positive multipliers on every sine mode and the initial function is nonzero. The limiting distance is strictly positive if $`\alpha\ne0`$. In fact, equality in the weighted Cauchy–Schwarz inequality for the fidelity would make $`u_\tau`$ constant, so the phase-modulated initial sine would be an eigenfunction of the heat semigroup. At positive time its sine multipliers are distinct. A single sine mode with constant absolute amplitude ratio to the first sine could only be the first sine itself, which rules out a nonconstant factor $`e^{-\mathrm{i}\alpha x}`$. At $`\alpha=0`$, the limit is survival $`e^{-\pi^2\tau/2}`$ and zero disturbance.

## Wrong labels remain rare

Let $`T=W^{-1}B_+W`$. Its entries are nonnegative and each row sums to one because $`Aw=w`$. The sum of the entries in any column of $`A`$ is at most $`1/p`$. Thus $`w^{\mathsf T}T\le [(1+1/p)/2]w^{\mathsf T}`$ entrywise. Jensen's inequality applied row by row gives, for any complex vector $`h`$,

```math
\sum_j w_j|(T^a h)_j|^2
\le \left(\frac{1+1/p}{2}\right)^a\sum_j w_j|h_j|^2.
```

The first wrong report after $`a`$ correct reports and before any abstention has probability $`\|K_-K_+^a c\|^2`$. Commuting $`K_-`$ to the first step and applying the bound gives $`\|K_-K_+^a c\|^2\le[(1+p)/2]^a\|K_-c\|^2`$. Summing the geometric series bounds the probability of **ever** getting a wrong label before the first abstention:

```math
\Pr(\text{a wrong label before abstention})
\le \frac{2\|K_-c\|^2}{1-p}
=O_\alpha\!\left(\frac{\log L}{L^2}\right)
\qquad (\delta=\alpha/L).
```

The last step uses the [one-use probability](phase-mismatch.md#size-and-alignment-scales), which is $`O_\alpha((\log L)/L^4)`$. Hence the probability of $`m`$ conclusive reports has the same positive limit as $`P_{m,0}`$. Conditioned on $`m`$ conclusive reports, the chance of any wrong label tends to zero. If the reported labels are ignored after this conditioning, the retained reference differs from the all-correct conditional state by at most the conditional probability of a wrong sequence in trace distance. The same nonzero limiting disturbance therefore applies to the reference received when the experimenter conditions only on conclusive reports.

For example, at $`L=512`$, $`\alpha=3`$ and $`m=\operatorname{round}(0.2L^2)`$, the all-correct probability is approximately $`0.281883`$ and its conditional trace distance is approximately $`0.481082`$. This is the return and yield for the specified sine-weight receiver, repeated two-copy signal batches and a persistent offset. It leaves open optimization over receiver designs, adaptive realignment and different offset processes.

[Verification](../verification/README.md) · [Related work](../references/RELATED_WORK.md#repeated-use-and-limits)
