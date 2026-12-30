# Scientific account

A photon detection resets the emitter to its ground state. At resonant drive, the conditional amplitude for an excitation oscillates, and the photon waiting law records that oscillation. Independent detection loss changes the pole gap of the waiting law. This gap governs the state count needed to generate the same record with a finite autonomous classical arrival process.

1. [Model](model.md) derives the waiting law from conditional two-level dynamics and independent thinning. It defines the stationary record and allowed classical arrival models.
2. [Exact state count](exact-state-count.md) proves the spectral obstruction, constructs the smallest cycle allowed by that obstruction, and handles independent Poisson dark counts through stationary void probabilities.
3. [Finite timing](finite-timing.md) gives a quantified five-window exclusion of three-state autonomous models and explains the scope of finite-data inference for fixed state budgets.
4. [Full-period elapsed-gap bins](full-period-bins.md) proves the exact state count for the zero-dark-count record when each bin spans a whole number of oscillation periods.

The construction provides a classical simulator for the full stationary record at finite efficiency. The finite-window proofs only use stationary no-count events. See [related work](../references/RELATED_WORK.md) and [verification](../verification/README.md) for attribution and numerical checks.

## What one fixed-duration count distribution forces

For every fixed duration T > 0, [the full stationary count distribution](extension.md) requires at least min{M, 9} classical states when exact timestamps cost M. The timestamp construction gives equality for M ≤ 9. A single void probability would have no such power.

## [A random duration restores the full memory cost](random-clock.md)

For an independent, hidden Poisson number of fixed time steps, one exact count law forces the full timestamp memory cost, even when that cost is infinite.
