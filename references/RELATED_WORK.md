# Related work

The reference is a physical part of the input. Its exact return is required on each label branch so that the same reference can read the next batch. The [measurement](../science/receiver.md) borrows charge-sector discrimination tools and adds a coherent output constraint.

## Constrained measurements and reference states

[Ahmadi, Jennings and Rudolph, “The Wigner–Araki–Yanase theorem and the quantum resource theory of asymmetry”](https://doi.org/10.1088/1367-2630/15/1/013057) develops the reduction from conserved-charge measurement to discrimination in invariant sectors and constructs optimal instruments for selected qubit tasks. Section 3.1 discusses restoring the measured signal on a success branch by swapping in a paid additional coherent qubit. Here the returned system is the prepared reference ladder. Its level weights must be supplied by an allowed coherent charge transfer, as expressed by the pointwise constraints in the receiver program. Their minimum-error sine-amplitude reference and the sine-weight reference for our two-copy exact-return objective solve different optimizations.

[Van Enk, “Quantifying the resource of sharing a reference frame”](https://arxiv.org/abs/quant-ph/0410083) develops refbit-assisted unambiguous discrimination as a communication primitive. The refbits help identify a signal and are spent by the protocol. When reference discarding is allowed here, the familiar sector discrimination formula yields the finite-difference benchmark in the [copy-parity analysis](../science/parity-law.md).

[Gour and Spekkens, “The resource theory of quantum reference frames”](https://doi.org/10.1088/1367-2630/10/3/033023) characterizes covariant Kraus operators by charge shifts and treats stochastic transformations of a supplied pure state. The present two-label problem imposes two conditions on every conclusive Kraus operator: it kills the opposite sign and restores the reference coherent amplitudes on the correct sign. Their conjunction excludes both endpoint shifts and leads to the finite program.

## Repeated use and limits

[Bartlett, Rudolph, Spekkens and Turner, “Degradation of a quantum reference frame”](https://doi.org/10.1088/1367-2630/8/4/058) studies bounded-error longevity for phase and direction references changed by successive measurements. Its phase example in Section IV carries an averaged reference across single-signal readouts and finds quadratic longevity using a later discrimination probability. [Ahmadi, Jennings and Rudolph](https://arxiv.org/abs/1005.0798) derive conditioned evolution for a spin-direction reference under selective measurements and coherent interactions. In the [repeated two-copy phase receiver](../science/repeated-use.md), one persistent offset produces an exact sequence-conditioned probability and fidelity law up to the first abstention. The quadratic time scale has a weighted heat limit, with finite disturbance of the surviving reference and vanishing probability of a wrong report. Fresh pairs carry phase coherence and are charged on every attempt.

[Lostaglio and Müller, “Coherence and asymmetry cannot be broadcast”](https://doi.org/10.1103/PhysRevLett.123.020403) constrains deterministic broadcasting of asymmetry from a finite-dimensional source. The output label here is invariant, each incoming batch is already asymmetric, and the reference may be lost on the recorded failure branch.

The educational anchor, [Bartlett, Rudolph and Spekkens, “Reference frames, superselection rules, and quantum information”](https://doi.org/10.1103/RevModPhys.79.555), provides the operational interpretation of the shared unknown phase and of measurements with finite references. The project's [bridge](../learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) identifies the relevant sections.

## Equal signal count and charge span

[Finite Phase Reference Tradeoff](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff/blob/3624b673802fb48caae5c626af6a715a19183f8c/science/diagonal.md) obtains the disposable optimum from a finite grid, bounds it below for every profile and supplies an explicit family of token weights. Its fixed-span asymptotics address a different limit. The [return proof](../science/diagonal-return.md) uses the [zeros and coefficient estimates](../science/token-polynomial.md) for that family to enforce one physical transfer law across all charges. The [four-copy converse](../science/four-copy.md) instead optimizes weights and transfers jointly and allows asymmetric choices.

The [pure-catalyst result of van Luijk, Werner and Wilming](https://arxiv.org/pdf/2301.09877) concerns unconditional return. Here each conclusive sign must restore the original pure reference, and abstention may consume it.

[Bibliography](references.bib) · [Model](../science/model.md)

## Immediate decisions with delayed return

[Streaming Phase Reference Readout](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/finite-width.md) supplies the pure-history reduction and the charge-window accounting. Its single-copy guess rule allows errors. The [three-copy test](../science/terminal-return.md) instead annihilates the opposite input at every live history. Combining that filter with the streaming splits permits a terminal token that need not be available after each prefix.
