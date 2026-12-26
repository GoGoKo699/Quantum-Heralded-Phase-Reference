# Return the token after the last sign

For two independent signs, giving the receiver time to restore its reference raises the best success probability from $`1/4`$ to $`5/16`$ on the **same two levels**. One extra level raises it to $`7/16`$. There is a fourth value if the token must come back after the first sign but another charged system can accompany it.

| Between the signs | Total span | Optimal probability for both |
| --- | --- | --- |
| Original token and neutral records | 1 | $`1/4`$ |
| Any memory | 1 | $`5/16`$ |
| Original token and a charged residue allowed | 2 | $`3/8`$ |
| Any memory | 2 or more | $`7/16`$ |

## The experiment

Supply one token $`|b_\phi\rangle=(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2`$. For each independent fair sign $`s`$ supply **three** copies of $`(|0\rangle+s e^{i\phi}|1\rangle)/\sqrt2`$ at once. The common phase is unknown. Require an immediate irrevocable label or abstention before the next triple. A wrong sign is forbidden for every word and phase, even if the run later fails. Count only runs with all labels and exact return of the phase-oriented pure token. A failed run can stop and abstain forever.

Use the [charge-conserving model](model.md). Count the span (highest minus lowest charge) of **all** quantum memory between arrivals, separately on each classical record. Invariant ancillas and arbitrary neutral memory are allowed. The returned token can be transferred back to its designated register by a charge-preserving swap. Only its state is prescribed.

The [streaming receiver's refinement and pooling argument](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/finite-width.md) lets us keep pure branches with one vector per charge. Here the sign can never be guessed incorrectly. This changes both the available mass and the final objective.

## What can cross one deadline?

Represent a branch by its subnormalized charge weights $`x_j`$, zero off its support. They include its probability. Resolve a covariant instrument into definite-shift Kraus outcomes, and express all child weights back in the input total-charge coordinates. A child may translate its whole interval by a known shift. Include the fresh sign's fair prior when summing the weights of both reported signs.

**The exact budget.** Any family of child profiles whose sum is bounded pointwise by the following profile can be produced, with the same family for either input sign.

```math
F(x)_q=\frac14\min\{x_q+3x_{q-2},\ 3x_{q-1}+x_{q-3}\}.
```

Conversely every instrument obeys that bound on its summed prior-weighted output. In the [parity decomposition](receiver.md), the two arguments inside the minimum are eight times the squared norms $`e_q,o_q`$ of the even and odd signal components. For a map reporting $`s`$, the zero on the opposite sign forces its two component images to agree up to $`s`$. Each has half the correct output amplitude. Summing their squared norms over both reports and all refinements and using the contraction bound gives at most $`2e_q`$ and $`2o_q`$ in prior-weighted mass. The wrong input must vanish in each sector separately because the output charges of a fixed shift are orthogonal. This reasoning applies at every live prefix.

To attain a split with target weights $`y^\alpha_q`$ and shifts $`d_\alpha`$, use the conclusive rows

```math
\frac{\sqrt{y^\alpha_q}}{2}
 |q-d_\alpha\rangle
 \left(\frac{\langle E_q|}{e_q}
       +s\frac{\langle O_q|}{o_q}\right).
```

Omit zero rows. Sum over $`q`$ **inside** each Kraus operator. The two signs cancel the off-diagonal terms of the effect, and the budget bounds its two diagonal entries by one. Complete with an abstention. Each child has the required relative phases up to a global phase. Only the sign and the split label need be recorded. No measurement reveals $`q`$.

Pooling is valid for upper bounds because $`\sum_i F(x_i)\le F(\sum_i x_i)`$. To undo a feasible pool, a diagonal filter can split a pure profile into any dominated family by taking square roots of the mass fractions at each charge. Degeneracies can be restored by within-sector rotations. Thus neither hidden refinements nor neutral memory enlarge the budget.

## The last step is a matching problem

A successful pure token factors from everything else. Resolving the remaining output by charge gives equal masses on two adjacent input sectors for each refined shift. If $`f_j`$ is the mass used at **each end** of edge $`(j,j+1)`$, the optimal returned mass from a budget $`y`$ is

```math
R(y)=\max_{f\ge0}\left\{2\sum_j f_j:
                   f_{j-1}+f_j\le y_j\right\}.
```

The rows above attain any such packing. Combine the last filter and sign test before announcing the final label. This is also how to read the first-return constraint if the token is the only charged system kept.

## Four exact two-sign calculations

With $`b=(1,1)/2`$, the first budget on charges 1 through 3 is $`F(b)=(1,3,1)/8`$.

1. **Sole token.** The two outer weights bound the two edge flows by $`1/8`$ each, attainable together. The next sign is independent, so the same $`1/2`$ factor applies again. This rule gives $`2^{-n}`$ for $`n`$ signs.
2. **Terminal return, span one.** Any first child has adjacent weights $`(a,b')`$. Its second budget, omitting exterior zeros, is
   $`(\min(b',3a),3\min(a,b'),\min(a,3b'))/4`$.
   Edge flows use one outer site each, so the returned mass is at most $`(a+b')/2`$. Summing gives $`5/16`$. Split the first budget into $`(2,3,0)/16`$ and $`(0,3,2)/16`$. On each child both outer weights can be used in full because the center covers their sum.
3. **Return with extra charge.** A pure returned token tensored with any residue contributes a sum of adjacent equal pairs. Thus the pooled first profile is $`(a,a+b',b')`$ with both outside weights at most $`1/8`$. The largest profile $`(1,2,1)/8`$ comes from two balanced tokens with total probability $`1/2`$. Rotate the middle charge vector to the symmetric one-excitation state. The second budget is $`(2,4,4,2)/32`$, fully packed by flows $`(2,2,2)/32`$. This proves $`3/8`$, even allowing larger span under this return rule.
4. **Terminal return, span two.** Keep the whole first budget coherently. Its next budget $`(3,4,4,3)/32`$ packs fully with flows $`(3,1,3)/32`$. Pooling bounds every larger-memory strategy by the same $`7/16`$.

## What changes for long words?

For unrestricted span the exact finite answer is $`R(F^n(b))`$. The upper bound follows by pooling in cumulative input coordinates, and keeping one coherent profile attains it. The [streaming analysis](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/main/science/heralded-words.md) proves that full success stays bounded away from zero exactly when the retained span is at least of order $`n^{1/3}`$. Reaching the unrestricted limiting probability requires span growing faster than that. The key is to let the profile change. An accepted step loses one eighth of the absolute third differences summed over all charges. Smoothing makes these losses summable on a growing ladder, and smooth splits keep them controlled on a finite ladder.

This conclusion concerns three aligned copies per independent sign. The [fixed-profile parity law](parity-law.md) constrains a receiver that restores its whole reference on each success. It does not impose that reset on a changing memory.

[Exact linear programs and matrix checks](../verification/README.md) · [Reference-frame bridge](../learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md)
