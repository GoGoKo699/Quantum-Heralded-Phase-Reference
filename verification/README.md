# Verification

From the repository root with Python 3.11 or later, install the numerical dependencies in your chosen environment and run all four checks.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_receiver.py
python3 verification/check_four_copy.py
python3 verification/check_phase_mismatch.py
python3 verification/check_repeated_use.py
```

The receiver check constructs the conclusive Kraus operators on finite charge ladders. It tests completeness, annihilation of the wrong sign and vector-level return of the reference at nonzero common phase. It also solves the fixed-profile linear program at six widths for two copies and compares with the cosine law. It verifies the explicit three-copy witness and the finite converse at three widths. Its larger-width table gives achievable witness failures. For more than two copies, the table uses the sine-power construction and discards the extra copy of an odd batch.

The [four-copy proof](../science/four-copy.md) has its own exact check. It uses SymPy to isolate the algebraic optimizer, test sector inequalities and certify polynomial signs over the asymmetric parameter ranges. The [large-batch construction](../science/diagonal-return.md) relies on analytic estimates. Its conclusion does not follow from sampling finite sizes.

The mismatch check applies the two-copy Kraus matrices in the full signal space, including unequal phase offsets and arbitrary reference phases. It compares conclusive probabilities and conditional return distance with the formulas and checks the squared-sine profile. The repeated-use check independently contracts the full two-qubit charge-sector rows on sequences of actual output states and compares them with the sine-mode law. It checks aligned return, rearranged error records, the first-wrong bound and finite-ladder convergence to a separate quadrature of the continuum formulas.

The finite checks supplement the analytical [receiver proof](../science/receiver.md), [copy-parity asymptotics](../science/parity-law.md), [phase mismatch bounds](../science/phase-mismatch.md) and [repeated-use limits](../science/repeated-use.md).

## Three copies per arriving sign

Run `python3 verification/check_terminal_return.py` with NumPy. An exact rational simplex computes all four two-sign optima in [terminal return](../science/terminal-return.md). A separate check constructs the sign maps on ordered triples, tests every sign word at three phases, checks contraction and tests the wrong first label before applying any later filter. Trying to keep the entire first success probability while balancing both span-one windows requires effect norm 5/4 and fails. These finite tests exercise the receiver and pair flows. The long-word bounds require the analytic argument.
