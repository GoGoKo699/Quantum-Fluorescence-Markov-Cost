# Quantum Fluorescence Markov Cost

**How many classical states does it take to reproduce the photon arrival times of a two-level atom?** A resonantly driven emitter can produce an exact timestamp record that no finite autonomous classical Markov model can generate. Missing any positive fraction of its photons makes a finite simulator possible. The smallest simulator grows as the detector approaches perfect efficiency.

Let $`\gamma`$ be the spontaneous decay rate, $`\Omega`$ the Rabi frequency, and $`\eta`$ the efficiency for detecting a fluorescence photon.

| Drive and detector | Minimum number of classical states |
| --- | ---: |
| At or below $`\Omega=\gamma/2`$, with $`0<\eta\le 1`$ | 3 |
| Above $`\Omega=\gamma/2`$, with $`0<\eta<1`$ | $`\lceil\pi/\arctan(g/b)\rceil`$ |
| Above $`\Omega=\gamma/2`$, with $`\eta=1`$ | No finite realization |

Here $`g`$ is the real-part gap from the dominant waiting-time pole to the complex pair, and $`b`$ is the pair's angular frequency. At fixed drive above threshold, the count diverges in proportion to $`1/(1-\eta)`$. For $`\Omega=\gamma`$, the minima are **28 states at 90% efficiency** and **273 states at 99% efficiency**.

An exact simulator uses a directed cycle with tuned transition rates. Its observed jumps reset the cycle, and the probability density for two closely spaced fluorescence detections vanishes quadratically. The lower bound permits arbitrary hidden transitions, state-dependent clicks, and hidden memory across clicks. It uses the probability of seeing no counts in a stationary time window. Any finite independent Poisson dark-count rate leaves the exact state threshold unchanged. A separate five-window test gives a finite error margin against all three-state models in the oscillatory regime.

## A random duration restores the full memory cost

Draw a Poisson number of equal time steps independently of the emitter, count over that interval, and forget its duration. A classical simulator for the one resulting population histogram needs exactly as many states as an exact timestamp simulator. [Derivation and limits](science/random-clock.md) · [Finite check](verification/check_random-clock.py)

## What one fixed-duration count distribution forces

For every fixed duration T > 0, [the full stationary count distribution](science/extension.md) requires at least min{M, 9} classical states when exact timestamps cost M. The timestamp construction gives equality for M ≤ 9. A single void probability would have no such power.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## Full-period fluorescence bins

When the detector records the bin of each completed gap and the bin spans a whole number of oscillation periods, the exact count is **one, two, three, or four states** at zero dark counts. The four-state simulator uses an oscillation that vanishes at every bin boundary. The full-period proof includes a two-state Coxian example and a family whose exact-timestamp cost diverges while the binned cost stays at four.

[Full-period proof and examples](science/full-period-bins.md) · [Quantum Waiting-Time Aliasing](https://github.com/GoGoKo699/Quantum-Waiting-Time-Aliasing)

## Read and reproduce

| Question | Route |
| --- | --- |
| Where do the poles come from and what can the simulator use? | [Fluorescence and the observation model](science/model.md) |
| Why is the state threshold exact? | [Spectral bound and matching cycle](science/exact-state-count.md) |
| What changes when elapsed gaps are binned over a full period? | [Exact count for full-period bins](science/full-period-bins.md) |
| What can a finite timing record establish? | [Stationary void tests](science/finite-timing.md) |
| Which ingredients come from earlier work? | [Related work](references/RELATED_WORK.md) |
| How can I work through the proof? | [Learning route and 30 milestones](learning/README.md) |

~~~sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/verify_full_period.py
~~~

The [verification guide](verification/README.md) documents both checks. The exact-timestamp theorem includes independent Poisson dark counts. The full-period gap theorem assumes zero dark counts. The finite-window result specifies its sample model and tolerance.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
