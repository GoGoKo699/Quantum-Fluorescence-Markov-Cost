# Reproduce the numerical checks

From the repository root, run the verifier with Python 3.10 or later.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The verifier builds the emitter's hidden no-click generator directly from its Hamiltonian and jump operator. It checks the physical waiting transform against the rational formula at real and complex Laplace arguments. It then constructs classical serial chains or nonuniform directed cycles, verifies positive rates and reset normalization, and compares their transforms with the optical calculation.

The stationary checks compare the quantum and classical void probability at four delays and the density of a two-click record with a final empty interval. Three dark-count rates cover the clean detector and two independent Poisson backgrounds. Both simulators treat the recorded clicks as unlabelled.

The cases include real poles, a repeated pole at the critical drive, a regular four-state cycle at a sector boundary, nonuniform cycles up to 273 states, and the underdamped perfect-efficiency limit. That limit tests the waiting-law zero and the pole gap. The analytical argument supplies the impossibility result.

The verifier also checks the five stationary samples, spectral sector slack, and quantitative separation margin above $`8\times10^{-5}`$ in the [finite-timing example](../science/finite-timing.md).

A successful run ends with the following lines.

```text
Five-window three-state exclusion margin: 8.77973482e-05
Waiting transforms, directed cycles, and unlabelled dark-count records agree.
```

## Full-period elapsed-gap checks

Run the elapsed-gap verifier from the repository root with the same requirements.

```sh
python verification/verify_full_period.py
```

The verifier constructs the reset generators and compares their sampled survival with the fluorescence survival. It checks nonnegative rates, normalization, and preservation of the bin probabilities in the one-, two-, three-, and four-state regimes. The checks include both reference examples and cases in which the timestamp count exceeds four. The [full-period proof](../science/full-period-bins.md) supplies the minimum-state claims.

## What one fixed-duration count distribution forces

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.

## [A random duration restores the full memory cost](../science/random-clock.md)

Run `python3 verification/check_random-clock.py` from the repository root with Python 3.11 and numpy, scipy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.
