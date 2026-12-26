# Quantum Heralded Phase Reference

**Can a finite quantum phase reference read a signal and come back intact?** A charge-conserving receiver can read the binary phase of two identical qubits without ever reporting a wrong label. Whenever it reports a label, it returns the original reference in exactly the same phase-oriented state.

The receiver uses a pure ladder reference on charges $`0,\ldots,N`$ and signal copies with the same unknown common phase. It can abstain. The phase reference may be consumed on an abstention.

| Input batch | Best performance with exact return |
| --- | --- |
| One signal copy | No conclusive outcome is possible. |
| Two signal copies | Success probability $`\cos(\pi/(N+2))`$. |
| Fixed $`k\ge 2`$ copies | Failure probability $`\Theta_k(N^{-2\lfloor k/2\rfloor})`$ as $`N`$ grows. |

For two copies, the optimal reference weights follow a sine profile. The receiver resolves even and odd signal charges coherently inside each total-charge block. An invariant flag records the answer, and the block index remains coherent so the reference can be used again.

For fixed batch size, exact return makes copy parity matter. Three copies halve the leading failure constant while keeping the same exponent as two. Four copies raise the exponent from two to four. A receiver that may discard the reference reaches exponent $`k`$ for every fixed $`k`$.

## When the batch grows with the reference

For $`k=N=n`$, requiring exact return costs at most a bounded factor in abstention, for both even and odd $`n`$. Each receiver can choose its own token. The two optimal failure probabilities have order

```math
\sqrt n\left(\frac{2}{3\sqrt3}\right)^n .
```

[Finite Phase Reference Tradeoff](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff) proves the disposable bound for every profile and supplies the token weights. The [return construction](science/diagonal-return.md) turns an upper bound on sector overlaps into one feasible distribution of charge transfers. This comparison leaves the limiting ratio open.

For [four copies on five levels](science/four-copy.md), reusing the disposable optimizer costs $`4/39`$ in failure probability. The best return profile lowers it to $`0.06367065409\ldots`$. Its symmetry follows from a converse that allows unequal shifts and missing levels.

## Returning the token at the end of a word

Suppose each independent sign comes in three copies and must be read immediately without error. With one balanced two-level token, the probability of reading two signs is **1/4** if only the restored token carries phase between rounds. Allow the token to change until the end and this rises to **5/16** on two levels or **7/16** on three.

The [terminal-return analysis](science/terminal-return.md) gives the exact charge budget for each sign and the final pairing rule. [Streaming Phase Reference Readout](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout) shows how to split that budget as the word grows. A charge span of order $`n^{1/3}`$ is necessary and sufficient to keep the chance of a complete word and exact return bounded away from zero.

## Repeated use with imperfect alignment

Exact return assumes that the signals and the reference share a phase. Under a persistent offset of order $`L^{-1}`$ on a ladder of $`L-1`$ levels, the same receiver can give order $`L^2`$ consecutive labels with positive probability and vanishing risk of any wrong label. The retained reference still has a nonzero limiting disturbance. The [repeated-use law](science/repeated-use.md) gives the exact probability and return fidelity of each conclusive sequence.

Under small relative phase mismatch, a squared-sine profile suppresses wrong labels and return disturbance more effectively than the success-optimal sine profile. Its leading ideal abstention constant is twice as large.

## Read the science

| Question | Route |
| --- | --- |
| What is the input, and what does exact return guarantee? | [Model and reuse](science/model.md) |
| How does the receiver work, and why is its two-copy probability optimal? | [Finite receiver and charge-transfer program](science/receiver.md) |
| Why do odd batches pay a penalty? | [Copy parity and the disposable reference comparison](science/parity-law.md) |
| What happens when both resources grow? | [Exact return](science/diagonal-return.md) and [token polynomial](science/token-polynomial.md) |
| Can asymmetry help at four copies and span four? | [Global optimum](science/four-copy.md) |
| What happens if the source and reference phases do not quite match? | [Phase mismatch and reference design](science/phase-mismatch.md) |
| What happens across many attempts with the same offset? | [Exact conclusive records and diffusive reuse](science/repeated-use.md) |
| How does this connect to existing measurements and reference frames? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the project

The educational anchor is **Stephen D. Bartlett, Terry Rudolph, and Robert W. Spekkens, “Reference frames, superselection rules, and quantum information” (2007)**. The [educational bridge](learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) connects shared phase, charge sectors and relational measurements to the receiver. The [30-milestone map](learning/MILESTONES.md) develops the proofs and their operational consequences in order. [llms.txt](llms.txt) lists reading routes by question.

## Reproduce the finite checks

Run the commands in [Verification](verification/README.md) to reconstruct the receiver, solve finite linear programs, verify the four-copy optimum with exact arithmetic and check single-batch mismatch and repeated conclusive records against direct state calculations.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
