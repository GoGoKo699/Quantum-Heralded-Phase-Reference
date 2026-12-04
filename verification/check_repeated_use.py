from math import pi

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import dst, idst


def sine_ladder(length):
    rungs = np.arange(1, length)
    weights = np.sin(pi * rungs / length)
    return rungs, weights / weights.sum(), np.cos(pi / length)


def direct_operators(weights, success, orientation, offset, sign):
    """Contract the full two-qubit input against the fixed charge-sector rows."""
    width = weights.size
    template = np.sqrt(weights)
    charges = (0, 1, 1, 2)  # Two-qubit computational basis.
    qubit = np.array([1, sign * np.exp(1j * (orientation + offset))]) / np.sqrt(2)
    signal = np.kron(qubit, qubit)
    output = {label: np.zeros((width, width), complex) for label in (1, -1)}
    for rung in range(width):
        total_charge = rung + 1
        rows = np.zeros((2, width, 4))
        for word, excitation in enumerate(charges):
            input_rung = total_charge - excitation
            if 0 <= input_rung < width:
                rows[excitation % 2, input_rung, word] = template[input_rung] / 2
        norms = np.sum(rows**2, axis=(1, 2))
        even, odd = (rows / norms[:, None, None]) @ signal
        for label, operator in output.items():
            operator[rung] = np.sqrt(success) * template[rung] * (even + label * odd) / 2
    return output


def spectral_output(length, offset, orientation, reports, wrong):
    """Return the unnormalized vector from the commuting sine-mode law."""
    rungs, weights, success = sine_ladder(length)
    phases = np.exp(1j * rungs * offset)
    cosine_ratio = np.cos(pi * rungs / length) / success
    correct_modes = (1 + cosine_ratio) / 2
    wrong_modes = (cosine_ratio - 1) / 2
    # Exact first and last mode values avoid propagating roundoff in zero branches.
    correct_modes[0], correct_modes[-1] = 1, 0
    wrong_modes[0], wrong_modes[-1] = 0, -1
    initial_modes = dst(weights * phases.conj(), type=1, norm="ortho")
    output_modes = initial_modes * correct_modes ** (reports - wrong) * wrong_modes**wrong
    vector = (
        success ** (reports / 2)
        * phases
        * np.exp(1j * (rungs - 1) * orientation)
        * idst(output_modes, type=1, norm="ortho")
        / np.sqrt(weights)
    )
    return np.exp(1j * reports * (orientation + offset)) * vector


def probability_distance(reference, output):
    probability = np.vdot(output, output).real
    orthogonal = output - np.vdot(reference, output) * reference
    return probability, np.linalg.norm(orthogonal) / np.sqrt(probability)


def continuum_limit(alpha, tau):
    nodes, weights = leggauss(128)
    grid, quadrature = (nodes + 1) / 2, weights / 2
    modes = np.arange(1, 25)
    sine = np.sin(pi * np.outer(grid, modes))
    ground = np.sin(pi * grid)
    phase = np.exp(1j * alpha * grid)
    coefficients = 2 * sine.T @ (quadrature * ground * phase.conj())
    damped = coefficients * np.exp(-pi**2 * (modes**2 - 1) * tau / 4)
    ratio = phase * (sine @ damped) / ground
    measure = quadrature * (pi / 2) * ground
    measure /= measure.sum()
    norm = measure @ np.abs(ratio)**2
    variance = measure @ np.abs(ratio - measure @ ratio)**2
    return np.exp(-pi**2 * tau / 2) * norm, np.sqrt(variance / norm)


def verify_direct_paths():
    rng = np.random.default_rng(221)
    orientation = 0.478
    max_vector_error = 0.0
    for length in (3, 8, 13, 32):
        rungs, weights, success = sine_ladder(length)
        reference = np.sqrt(weights) * np.exp(1j * orientation * (rungs - 1))
        for offset in (0.0, 3 / length, -0.77, pi):
            operators = {
                sign: direct_operators(weights, success, orientation, offset, sign)
                for sign in (1, -1)
            }
            pairs = [(), ((1, 1),), ((1, 1), (-1, 1), (1, 1)), ((-1, 1), (1, 1), (1, 1))]
            pairs.append(tuple((1, 1) for _ in range(round(0.2 * length**2))))
            pairs.append(tuple(zip(rng.choice((1, -1), 12), rng.choice((1, -1), 12))))
            for record in pairs:
                state = reference
                wrong = 0
                for sign, label in record:
                    state = operators[sign][label] @ state
                    wrong += label != sign
                expected = spectral_output(length, offset, orientation, len(record), wrong)
                np.testing.assert_allclose(state, expected, rtol=0, atol=3e-13)
                max_vector_error = max(max_vector_error, np.max(np.abs(state - expected)))
                if np.vdot(state, state).real > 1e-9:
                    np.testing.assert_allclose(
                        probability_distance(reference, state),
                        probability_distance(reference, expected),
                        rtol=0,
                        atol=5e-8,
                    )
    print(f"Direct two-qubit sequences matched the sine law, max vector error {max_vector_error:.2e}.")


def verify_first_wrong():
    for length in (3, 8, 13, 32, 64):
        _, weights, success = sine_ladder(length)
        reference = np.sqrt(weights)
        for offset in (0.0, 3 / length, -0.72):
            operators = direct_operators(weights, success, 0.0, offset, 1)
            one_wrong = np.linalg.norm(operators[-1] @ reference)**2
            state = reference
            total = 0.0
            for correct in range(80):
                first_wrong = np.linalg.norm(operators[-1] @ state)**2
                assert first_wrong <= ((1 + success) / 2) ** correct * one_wrong + 1e-14
                total += first_wrong
                state = operators[1] @ state
            assert total <= 2 * one_wrong / (1 - success) + 1e-14
    print("First-wrong branch and unconditional geometric bounds passed.")


def verify_scaling():
    tau = 0.2
    np.testing.assert_allclose(
        continuum_limit(0.0, tau), (np.exp(-pi**2 * tau / 2), 0), rtol=0, atol=4e-8
    )
    for alpha in (1.0, 3.0):
        limit = continuum_limit(alpha, tau)
        assert limit[0] > 0 and limit[1] > 0
        values = []
        for length in (64, 128, 256, 512):
            _, weights, _ = sine_ladder(length)
            output = spectral_output(length, alpha / length, 0.0, round(tau * length**2), 0)
            values.append(probability_distance(np.sqrt(weights), output))
        np.testing.assert_allclose(values[-1], limit, rtol=0, atol=1e-5)
        print(
            f"Offset coefficient {alpha:g}: length 512 survival {values[-1][0]:.8f}, "
            f"distance {values[-1][1]:.8f}; continuum {limit[0]:.8f}, {limit[1]:.8f}."
        )


if __name__ == "__main__":
    verify_direct_paths()
    verify_first_wrong()
    verify_scaling()
