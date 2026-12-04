"""Check the waiting law, positive classical realization, and dark-count extension."""

from dataclasses import dataclass
from math import asin, atan2, ceil, log, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.sparse import csr_matrix, diags, eye
from scipy.sparse.linalg import expm_multiply, spsolve


@dataclass(frozen=True)
class Case:
    omega: float
    efficiency: float
    expected_states: int | None
    gamma: float = 1.0


@dataclass(frozen=True)
class Poles:
    dominant: float
    gap: float
    pair_frequency_squared: float


@dataclass(frozen=True)
class Renewal:
    no_report: csr_matrix
    exit_rates: np.ndarray

    @property
    def states(self):
        return len(self.exit_rates)

    @property
    def reset(self):
        return np.eye(1, self.states)[0]

    def stationary(self):
        occupation = spsolve(-self.no_report.T.tocsc(), self.reset)
        return occupation / np.sum(occupation)


def optical_model(case):
    """Build both optical superoperators using column-stacked density matrices."""
    identity = np.eye(2)
    hamiltonian = case.omega / 2 * np.array([[0, 1], [1, 0]])
    lowering = sqrt(case.gamma) * np.array([[0, 1], [0, 0]])
    decay = lowering.conj().T @ lowering
    emission = np.kron(lowering.conj(), lowering)
    coherent = -1j * (
        np.kron(identity, hamiltonian) - np.kron(hamiltonian.T, identity)
    )
    unconditional = coherent + emission - (
        np.kron(identity, decay) + np.kron(decay.T, identity)
    ) / 2
    observed = case.efficiency * emission
    trace = identity.reshape(4, order="F")
    ground = np.array([1, 0, 0, 0])
    steady_system = unconditional.copy()
    steady_system[0] = trace
    steady = np.linalg.solve(steady_system, ground)
    assert_allclose(unconditional @ steady, 0, atol=1e-12)
    assert_allclose(trace @ steady, 1, atol=1e-12)
    return unconditional - observed, observed, ground, steady, trace


def waiting_transform(case, s):
    a = case.gamma / 2
    k = a * case.omega**2
    b = case.omega**2 - a**2
    return case.efficiency * k / ((s + a)**3 + b * (s + a) - (1 - case.efficiency) * k)


def waiting_poles(case):
    a = case.gamma / 2
    b = case.omega**2 - a**2
    k = a * case.omega**2
    lower = sqrt(max(-b, 0))
    if case.efficiency == 1:
        x = lower
    else:
        x = brentq(lambda x: x**3 + b * x - (1 - case.efficiency) * k, lower, a)
    return Poles(x - a, 3 * x / 2, b + 3 * x**2 / 4)


def sector_order(gap, frequency):
    quotient = pi / atan2(gap, frequency)
    nearest = round(quotient)
    if np.isclose(quotient, nearest, rtol=2e-13, atol=0):
        return nearest
    return ceil(quotient)


def cycle_angles(gap, frequency, states):
    angle_limit = 2 * atan2(gap, frequency)
    if np.isclose(states * angle_limit, 2 * pi, rtol=2e-13, atol=0):
        return np.full(states, angle_limit)

    ratio = gap / frequency

    def log_radius(angle):
        denominator_shift = -2 * sin(angle / 2)**2 + ratio * sin(angle)
        return -np.log1p(denominator_shift)

    def closure(last):
        middle = (2 * pi - angle_limit - last) / (states - 2)
        return log_radius(angle_limit) + (states - 2) * log_radius(middle) + log_radius(last)

    singularity = (pi + angle_limit) / 2
    upper = (angle_limit + singularity) / 2
    while closure(upper) < 0:
        upper = (upper + singularity) / 2
    last = brentq(closure, angle_limit, upper, xtol=1e-14)
    middle = (2 * pi - angle_limit - last) / (states - 2)
    return np.array([angle_limit, *([middle] * (states - 2)), last])


def positive_cycle(case, poles):
    gap, frequency = poles.gap, sqrt(poles.pair_frequency_squared)
    states = sector_order(gap, frequency)
    angles = cycle_angles(gap, frequency, states)
    holding = gap + frequency / np.tan(angles)
    z = -gap + 1j * frequency
    multipliers = 1 + z / holding
    phase = np.concatenate(([1.0 + 0j], np.cumprod(multipliers)))
    assert_allclose(phase[-1], 1, atol=2e-11)

    raw_exit = 1 - ((1 - 1j * gap / frequency) * phase[:-1]).real
    assert_allclose(raw_exit[:2], 0, atol=2e-12)
    assert np.all(raw_exit[2:] > 0)
    raw_exit[:2] = 0
    raw_exit *= case.efficiency * case.gamma / 2 * case.omega**2 / abs(z)**2

    indices = np.arange(states)
    successor = (indices + 1) % states
    cycle = csr_matrix((holding, (indices, successor)), shape=(states, states))
    cycle -= diags(holding, format="csr")
    assert np.all(holding > 0)
    assert_allclose(cycle @ phase[:-1], z * phase[:-1], rtol=2e-11, atol=2e-11)

    shifted = cycle + poles.dominant * eye(states, format="csr")
    harmonic = spsolve(-shifted.tocsc(), raw_exit)
    assert np.all(harmonic > 0)
    assert_allclose(harmonic[0], 1, rtol=2e-10)
    no_report = diags(1 / harmonic) @ shifted @ diags(harmonic)
    exit_rates = raw_exit / harmonic

    sector = np.tan(pi / states)
    assert gap / frequency >= sector - 2e-12
    if states > 2:
        assert gap / frequency < np.tan(pi / (states - 1)) + 2e-12
    return Renewal(no_report.tocsr(), exit_rates)


def classical_realization(case, poles):
    if poles.pair_frequency_squared > 0:
        if poles.gap == 0:
            return None
        return positive_cycle(case, poles)

    splitting = sqrt(-poles.pair_frequency_squared)
    midpoint = poles.dominant - poles.gap
    holding = -np.array([poles.dominant, midpoint + splitting, midpoint - splitting])
    assert np.all(holding > 0)
    no_report = diags([-holding, holding[:-1]], [0, 1], format="csr")
    return Renewal(no_report, np.array([0, 0, holding[-1]]))


def check_dark_records(optical, renewal, gamma):
    no_optical, click_optical, _, steady, trace = optical
    stationary = renewal.stationary()
    reset = renewal.reset
    ones = np.ones(renewal.states)
    exit_rates = renewal.exit_rates
    assert np.all(stationary > 0)
    assert_allclose(
        renewal.no_report.T @ stationary + (stationary @ exit_rates) * reset,
        0,
        atol=3e-11,
    )

    for dark_rate in gamma * np.array([0, 0.12, 1.7]):
        quantum_no_report = no_optical - dark_rate * np.eye(len(steady))
        quantum_report = click_optical + dark_rate * np.eye(len(steady))
        classical_no_report = renewal.no_report - dark_rate * eye(renewal.states, format="csr")
        assert_allclose(
            classical_no_report @ ones + exit_rates + dark_rate * ones,
            0,
            atol=3e-11,
        )

        for time in np.array([0, 0.07, 0.8, 3.0]) / gamma:
            q_void = trace @ (expm(quantum_no_report * time) @ steady)
            product_void = np.exp(-dark_rate * time) * trace @ (expm(no_optical * time) @ steady)
            c_void = stationary @ expm_multiply(classical_no_report * time, ones)
            assert_allclose(q_void, product_void, rtol=2e-10, atol=2e-12)
            assert_allclose(c_void, q_void, rtol=2e-10, atol=2e-12)

        # The windows specify two unlabelled events, followed by no event.
        intervals = np.array([0.21, 0.79, 1.31]) / gamma
        q_record = steady
        c_record = stationary
        for time in intervals[:-1]:
            q_record = quantum_report @ (expm(quantum_no_report * time) @ q_record)
            c_record = expm_multiply(classical_no_report.T * time, c_record)
            c_record = (c_record @ exit_rates) * reset + dark_rate * c_record
        q_density = trace @ (expm(quantum_no_report * intervals[-1]) @ q_record)
        c_density = c_record @ expm_multiply(classical_no_report * intervals[-1], ones)
        assert_allclose(c_density, q_density, rtol=2e-10, atol=2e-12)


def check_case(case):
    optical = optical_model(case)
    no_optical, click_optical, ground, _, trace = optical
    poles = waiting_poles(case)
    predicted = np.array([
        poles.dominant,
        poles.dominant - poles.gap + np.sqrt(-poles.pair_frequency_squared + 0j),
        poles.dominant - poles.gap - np.sqrt(-poles.pair_frequency_squared + 0j),
    ])
    if abs(poles.pair_frequency_squared) > 1e-12:
        # The full 4x4 generator also contains a decoupled Bloch component.
        # Check the three observable poles against the scalar denominator.
        a = case.gamma / 2
        b = case.omega**2 - a**2
        k = a * case.omega**2
        assert_allclose((predicted + a)**3 + b * (predicted + a), (1 - case.efficiency) * k, atol=3e-11)

    renewal = classical_realization(case, poles)
    for s in case.gamma * np.array([0, 0.07, 0.65, 2 + 0.5j, 7.0]):
        physical = trace @ click_optical @ np.linalg.solve(s * np.eye(4) - no_optical, ground)
        transform = waiting_transform(case, s)
        assert_allclose(physical, transform, rtol=2e-10, atol=1e-12)
        if renewal is not None:
            classical = spsolve(s * eye(renewal.states, format="csc") - renewal.no_report, renewal.exit_rates)[0]
            assert_allclose(classical, transform, rtol=2e-10, atol=1e-12)

    if renewal is None:
        assert case.expected_states is None and poles.gap == 0
        revival = 2 * pi / sqrt(poles.pair_frequency_squared)
        assert_allclose(trace @ click_optical @ expm(no_optical * revival) @ ground, 0, atol=2e-12)
        label = "infinite"
    else:
        assert renewal.states == case.expected_states
        assert np.all(renewal.exit_rates >= 0)
        assert_allclose(renewal.no_report.sum(axis=1).A.ravel(), -renewal.exit_rates, atol=3e-11)
        check_dark_records(optical, renewal, case.gamma)
        label = str(renewal.states)

    print(f"omega/gamma={case.omega / case.gamma:.6g}, eta={case.efficiency:.6g}, states={label}")


def check_finite_windows():
    # Check the explicit three-state exclusion in science/finite-timing.md.
    case = Case(4, 0.8, 39, gamma=2)
    dark_rate, radius = 0.2, 0.20
    poles = waiting_poles(case)
    frequency = sqrt(poles.pair_frequency_squared)
    assert sector_order(poles.gap, frequency) == case.expected_states
    interval = pi / (2 * frequency)
    complex_pole = poles.dominant - poles.gap + 1j * frequency
    rates = np.array([poles.dominant, complex_pole, complex_pole.conjugate()])
    a = case.gamma / 2
    k = a * case.omega**2
    rate = case.efficiency * k / (case.omega**2 + 2 * a**2)
    residues = case.efficiency * k / (3 * (rates + a)**2 + case.omega**2 - a**2)
    coefficients = rate * residues / rates**2
    nodes = np.exp((rates - dark_rate) * interval)

    no_report, _, _, steady, trace = optical_model(case)
    for index in range(6):
        time = interval * index
        physical = np.exp(-dark_rate * time) * (trace @ expm(no_report * time) @ steady)
        assert_allclose(physical, np.dot(coefficients, nodes**index), atol=2e-12)

    positive_node = nodes[0].real
    modulus = abs(nodes[1])
    assert radius < min(positive_node, modulus)
    slack = pi / 2 - asin(radius / modulus) - log((positive_node + radius) / (modulus - radius)) / sqrt(3)
    assert slack > 0.75
    vandermonde = nodes ** np.arange(3)[:, None]
    interpolation = 8 * abs(np.linalg.inv(vandermonde)).sum(axis=1) / abs(coefficients)
    distance = abs(nodes[:, None] - nodes)
    margins = []
    for center in range(3):
        other_nodes = np.arange(3) != center
        assert np.all(distance[center, other_nodes] > 2 * radius)
        numerator = radius * np.prod(distance[center, other_nodes] - radius)
        denominator = 0.0
        for node in range(3):
            other_basis_nodes = np.arange(3) != node
            denominator += interpolation[node] * np.prod(
                (distance[center, other_basis_nodes] + radius) / distance[node, other_basis_nodes]
            )
        margins.append(numerator / denominator)
    assert min(margins) > 8e-5
    print(f"Five-window three-state exclusion margin: {min(margins):.9g}")


def main():
    # This case sits on the angular boundary where the four cycle rates agree.
    omega = 0.6
    b = omega**2 - 0.25
    x = sqrt(b / 1.5)
    regular_efficiency = 1 - (x**3 + b * x) / (0.5 * omega**2)
    cases = [
        Case(0.2, 0.9, 3),
        Case(0.45, 0.1, 3),
        Case(0.5, 1, 3),
        Case(0.53, 0.7, 4),
        Case(omega, regular_efficiency, 4),
        Case(0.7, 0.99, 101),
        Case(1.0, 0.5, 7),
        Case(1.0, 0.9, 28),
        Case(1.0, 0.99, 273),
        Case(1.0, 1, None),
        Case(4.8, 0.9, 77, gamma=2.4),
    ]
    for case in cases:
        check_case(case)
    check_finite_windows()
    print("Waiting transforms, directed cycles, and unlabelled dark-count records agree.")


if __name__ == "__main__":
    main()
