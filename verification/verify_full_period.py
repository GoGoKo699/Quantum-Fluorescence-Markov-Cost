"""Numerically verify the reset chains for full-period fluorescence bins."""

from fractions import Fraction
from math import ceil, pi, sqrt

import numpy as np
from scipy.linalg import expm


def directed_cycle(rates):
    """Return the conservative row generator for a directed cycle."""
    generator = np.diag(-np.asarray(rates, dtype=float))
    indices = np.arange(len(rates))
    generator[indices, (indices + 1) % len(rates)] = rates
    return generator


def normalize_output(matrix, output):
    """Turn a positive linear density into an absorption-time model."""
    potential = np.linalg.solve(-matrix, output)
    np.testing.assert_allclose(potential[0], 1.0, rtol=2e-12)
    assert np.all(potential > 0)
    return matrix * potential[np.newaxis, :] / potential[:, np.newaxis]


def make_chain(q, g, b, periods):
    """Construct the minimal silent matrix using the theorem's pole data."""
    h = q + g
    nu = b / periods
    amplitude = (h * h + b * b) / (g * g + b * b)
    if g == 0:
        return np.array([[-q]])
    if b * b >= g * h:
        return np.array([[-h, g * amplitude], [0, -q]])
    if nu <= g / sqrt(3):
        u = (2 * g - sqrt(max(0, g * g - 3 * nu * nu))) / 3
        matrix = directed_cycle([u, u, 2 * g - 2 * u]) - q * np.eye(3)
        effective_amplitude = (h * h + nu * nu) / (g * g + nu * nu)
        weight = (amplitude - 1) / (effective_amplitude - 1)
        output = (1 - weight) * q * np.ones(3)
        output[2] += weight * q * (h * h + nu * nu) / (u * u)
        return normalize_output(matrix, output)

    omega = nu / 2
    c = q + sqrt(3) * omega
    matrix = directed_cycle([2 * omega / sqrt(3)] * 3) - q * np.eye(3)
    deficit = q * (g * h - b * b) / (g * g + b * b)
    phase = 2 * pi * np.arange(3) / 3
    output = q * amplitude * g / h + deficit / h * (
        (h - 2 * c) * np.cos(phase)
        + (c * c - c * h - omega * omega) / omega * np.sin(phase)
    )
    assert np.all(output > 0)
    chain = np.zeros((4, 4))
    chain[0, :2] = (-h, h)
    chain[1:, 1:] = normalize_output(matrix, output)
    return chain


def check_chain(q, g, b, periods, states):
    chain = make_chain(q, g, b, periods)
    assert chain.shape == (states, states)

    all_states = np.ones(states)
    exits = -chain @ all_states
    off_diagonal = chain - np.diag(np.diag(chain))
    rate_scale = max(q, g, b)
    assert np.min(exits) >= -1e-12 * rate_scale
    assert np.min(off_diagonal) >= 0
    reset = np.zeros(states)
    reset[0] = 1
    arrivals = np.outer(exits, reset)
    np.testing.assert_allclose((chain + arrivals) @ all_states, 0, atol=1e-12 * rate_scale)

    h = q + g
    delta = 2 * pi * periods / b
    amplitude = (h * h + b * b) / (g * g + b * b)
    nu = b / periods
    omega = nu / 2
    c = q + sqrt(3) * omega
    deficit = q * (g * h - b * b) / (g * g + b * b)
    for j in range(7):
        t = j * delta
        expected = real_survival(q, h, amplitude, t)
        actual = (expm(chain * t) @ all_states)[0]
        np.testing.assert_allclose(actual, expected, rtol=3e-10, atol=3e-13)
    if states == 4:
        for t in (0.1 / rate_scale, 0.5 / rate_scale, 1.5 / rate_scale):
            expected = real_survival(q, h, amplitude, t) - deficit / omega * np.exp(-c * t) * np.sin(omega * t)
            np.testing.assert_allclose((expm(chain * t) @ all_states)[0], expected, rtol=3e-11)

    one_step = expm(chain * delta)
    bin_exit = (np.eye(states) - one_step) @ all_states
    probabilities = [reset @ np.linalg.matrix_power(one_step, j) @ bin_exit for j in range(3)]
    assert min(probabilities) >= -1e-12


def real_survival(q, h, amplitude, time):
    """Evaluate the two-real-mode interpolation at a specified time."""
    return amplitude * np.exp(-q * time) - (amplitude - 1) * np.exp(-h * time)


def reference_cases():
    q, g, h = Fraction(1, 2), Fraction(3, 4), Fraction(5, 4)
    x = Fraction(1, 2)
    for drive, efficiency, b_squared, amplitude, slope, count in (
        (Fraction(5, 4), Fraction(4, 5), Fraction(7, 16), 2, Fraction(-1, 4), 4),
        (2, Fraction(11, 16), Fraction(19, 16), Fraction(11, 7), Fraction(1, 14), 2),
        (Fraction(13, 8), Fraction(19, 26), Fraction(13, 16), Fraction(19, 11), Fraction(-1, 22), 4),
    ):
        assert x**3 + (drive - 1) * x == (1 - efficiency) * drive
        assert b_squared == drive - 1 + 3 * x * x / 4
        assert amplitude == (h * h + b_squared) / (g * g + b_squared)
        assert slope == h - g * amplitude
        check_chain(float(q), float(g), sqrt(b_squared), 1, count)

    check_chain(1, 0, 0.5, 1, 1)
    check_chain(0.5, 0.75, sqrt(13) / 4, 3, 3)
    check_chain(0.5, 0.75, 0.75 / sqrt(3), 1, 3)
    check_chain(0.75, 0.25, 0.5, 1, 2)

    x = 0.01
    b, g, q = sqrt(3 * x / 4), 3 * x / 2, 1 - x
    assert ceil(pi / np.arctan(g / b)) > 4
    check_chain(q, g, b, 1, 4)


def stress_test():
    rng = np.random.default_rng(20261204)
    counts = np.zeros(5, dtype=int)
    for _ in range(1000):
        q, g = np.exp(rng.uniform(-2, 2, 2))
        b = sqrt(g * (q + g)) * np.exp(rng.uniform(-2, 1))
        periods = int(rng.integers(1, 9))
        if b * b >= g * (q + g):
            count = 2
        else:
            count = 3 if (b / periods) ** 2 <= g * g / 3 else 4
        check_chain(q, g, b, periods, count)
        counts[count] += 1
    assert all(counts[index] > 0 for index in (2, 3, 4))
    return counts


if __name__ == "__main__":
    reference_cases()
    checked = stress_test()
    print(f"Reference and boundary cases passed. Stress cases: {checked[2]} two-state, {checked[3]} three-state, {checked[4]} four-state.")
