# Fluorescence state count in 30 milestones

The first 13 milestones assemble the optical and probability models and the generator inequality. The following 17 develop the exact timestamp and full-period state counts and connect them to finite timing observations. Read [Lindqvist §§2.1–2.3.1](PHASE_TYPE_BRIDGE.md) for absorption times, representation order, and Coxian phases. The [Davies bridge](DAVIES_BRIDGE.md) gives the spectral reference and a worked critical-drive example.

| Phase | Milestones | Understanding target |
| --- | --- | --- |
| Background and preliminaries | [M01](#m01-driven-emitter)–[M07](#m07-poles-and-decay-modes) | Build the waiting transform from a driven emitter and its detection process. |
| Background and preliminaries | [M08](#m08-stationary-observation)–[M13](#m13-the-conservative-spectral-sector) | Connect empty windows and post-click gaps to phase-type waiting laws and hidden dynamics. |
| Narrative and innovation | [M14](#m14-the-fluorescence-transform)–[M20](#m20-the-state-count-lower-bound) | Extract continuous and sampled modes and use them to bound the autonomous state count. |
| Narrative and innovation | [M21](#m21-three-real-poles)–[M27](#m27-background-events-in-the-simulator) | Construct exact classical realizations for timestamps and full-period bins. |
| Narrative and innovation | [M28](#m28-state-counts-near-perfect-detection)–[M30](#m30-one-account-of-the-result) | Interpret the divergence, the scope of finite timing evidence, and the complete result. |

## Background and preliminaries

### M01 Driven emitter

**Question.** What competes inside the two-level emitter?

**Target and connection.** Identify the ground and excited states, the resonant drive that transfers amplitude, and radiative decay from the excited state. The drive and decay rates will set the boundary between real and oscillatory poles.

**Dependencies.** None.

**Source.** [Emitter model](../science/model.md).

### M02 Conditioning on silence

**Question.** How does the state evolve while no photon has been emitted?

**Target and connection.** Read the no-emission evolution as unnormalized quantum dynamics. Its lost norm measures the probability removed by emission, so the conditional evolution contains a waiting-time observable.

**Dependencies.** M01.

**Source.** [Quantum no-emission dynamics](../science/model.md).

### M03 Reset at emission

**Question.** Why is the preparation the same after each emitted photon?

**Target and connection.** Follow the jump from the excited state to the ground state. Connecting this reset to time-homogeneous driving explains the independence and equality in law of successive emission waits.

**Dependencies.** M01–M02.

**Source.** [Emission and renewal](../science/model.md).

### M04 Survival and density

**Question.** How are the probability of still waiting and the density of the next emission related?

**Target and connection.** Obtain the probability density from the rate at which the no-emission survival decreases. Relate it to the unnormalized excited-state population and the decay rate.

**Dependencies.** M02–M03.

**Source.** [Waiting-time law](../science/model.md).

### M05 Missed emissions

**Question.** Which physical intervals contribute to one detected wait?

**Target and connection.** Explain why a detected gap is a sum of an independent geometric number of emission waits when each emitted photon is kept independently. The physical emitter still resets at every emission.

**Dependencies.** M03–M04.

**Source.** [Independent detection losses](../science/model.md).

### M06 The waiting-time transform

**Question.** How does a Laplace transform simplify the law of a sum of waits?

**Target and connection.** Relate convolution of independent waiting densities to multiplication of their transforms. Combine this with the geometric distribution to express a lossy detector's waiting law using the lossless one.

**Dependencies.** M04–M05.

**Source.** [Detection transform](../science/model.md).

### M07 Poles and decay modes

**Question.** What does a real pole or complex conjugate pair tell us about a time-dependent probability?

**Target and connection.** Relate a pole to an exponential decay, a complex pair to a damped oscillation, and a repeated pole to a polynomial times an exponential. These are the signatures the observed record can constrain.

**Dependencies.** M06.

**Source.** [Pole conventions](../science/model.md) · [Critical-drive worked example](DAVIES_BRIDGE.md#work-through-the-critical-drive).

### M08 Stationary observation

**Question.** When does an observer open an empty-window test?

**Target and connection.** Distinguish the time from one click to the next from the residual time at an arbitrary stationary instant. Longer gaps have a proportionally greater chance of containing that instant.

**Dependencies.** M03–M04.

**Source.** [Stationary void probability](../science/model.md).

### M09 Residual survival

**Question.** How does interarrival survival determine a void probability?

**Target and connection.** Obtain the stationary residual survival by integrating the interarrival survival and dividing by the mean wait. This identifies an observable available from unlabelled stationary records.

**Dependencies.** M04, M08.

**Source.** [Stationary observation and renewal](../science/model.md).

### M10 Autonomous classical arrivals

**Question.** What is an internal state allowed to do in the classical simulator?

**Target and connection.** Interpret the no-click and recorded-click matrices as rates for silent evolution and output events. A recorded event may change the hidden state or leave it in place. The sum of the two matrices conserves total probability.

**Dependencies.** M08.

**Source.** [Classical comparator](../science/model.md) · [Davies §1](https://arxiv.org/pdf/1001.1693v1#page=1).

### M11 Absorption and restart

**Question.** When does a single absorption-time model reproduce a complete click stream?

**Target and connection.** Describe a waiting law using a transient generator, start state, and exit rates. A restart to the same state distribution after each exit makes the sequence of waits a renewal process. Use Lindqvist’s Eqs. (3)–(4) to derive both the post-click survival and its density from the same no-click matrix.

**Dependencies.** M03, M09–M10.

**Source.** [Lindqvist §2.1 and the absorption-time formulas](PHASE_TYPE_BRIDGE.md#read-the-transient-generator) · [Exact simulator](../science/exact-state-count.md).

### M12 Positivity and reachable paths

**Question.** Why does the generator exponential preserve nonnegative mass?

**Target and connection.** Use a scalar shift to express the exponential as a positive scalar times a series of nonnegative matrix powers. A positive-rate path from the initial support contributes strictly positive probability at positive times.

**Dependencies.** M10–M11.

**Source.** [Davies §2, proof of Lemma 2](https://arxiv.org/pdf/1001.1693v1#page=4) · [State-count converse](../science/exact-state-count.md).

### M13 The conservative spectral sector

**Question.** Which damped oscillations can a conservative finite-state generator support?

**Target and connection.** Interpret the sector inequality as a bound on frequency relative to damping for a given number of states. The optical model supplies observable modes, and the classical model needs a way to apply this inequality to its silent evolution.

**Dependencies.** M07, M10, M12.

**Source.** [Davies §2, Lemma 8 and Theorem 9, Eq. (6)](https://arxiv.org/pdf/1001.1693v1#page=6) · [Generator translation](DAVIES_BRIDGE.md#translate-the-generator).

## Narrative and innovation

### M14 The fluorescence transform

**Question.** How does detection efficiency change the rational waiting transform?

**Target and connection.** Combine the resonant two-level density with geometric thinning. Identify the terms in the cubic denominator set by the drive, decay, and independent missed-photon fraction.

**Dependencies.** M01–M07.

**Source.** [Fluorescence transform](../science/model.md).

### M15 The location of the three poles

**Question.** Where do the real pole and any complex pair sit as the drive and detection efficiency vary?

**Target and connection.** Factor out the largest real root of the shifted cubic. Obtain the real-part gap and oscillation frequency when the remaining roots are complex, and identify the repeated-root cases.

**Dependencies.** M07, M14.

**Source.** [Pole calculation and state count](../science/exact-state-count.md).

### M16 Modes visible in empty windows

**Question.** Which poles can be seen when timing starts at a stationary instant?

**Target and connection.** Track each decay mode as the density is integrated to give survival and integrated again to give stationary residual survival. Each pole here is nonzero, so both integrations preserve its location and order. For elapsed gaps, sample the post-click survival at bin edges and show that a full-period bin merges the complex conjugate pair into one sampled decay.

**Dependencies.** M07–M09, M15.

**Source.** [Stationary void and poles](../science/model.md) · [Full-period survival](../science/full-period-bins.md#fluorescence-gap-and-the-sampled-survival).

### M17 Independent dark counts

**Question.** What happens to the visible modes when background clicks are indistinguishable from photon clicks?

**Target and connection.** Multiply the fluorescence void probability by the probability of no independent Poisson background event. The exponential factor shifts the poles together, preserving the real-part gap, oscillation frequency, and multiplicities.

**Dependencies.** M09, M16.

**Source.** [Background counts and stationary observation](../science/model.md).

### M18 Reachable blocks and the leading pole

**Question.** Why does the measured tail bound the Perron eigenvalue of the block carrying the oscillation?

**Target and connection.** Use a positive probability of reaching a block and survival within it to bound the void from below. A block that decayed more slowly than the leading observable pole would force a slower tail.

**Dependencies.** M10, M12, M16–M17.

**Source.** [Accessible-block argument](../science/exact-state-count.md).

### M19 From a no-click block to a conservative generator

**Question.** How can the spectral bound for conservative dynamics constrain a block that loses mass?

**Target and connection.** Subtract the real Perron eigenvalue and conjugate by the diagonal matrix of its positive right vector. This gives zero row sums, preserves signs of off-diagonal rates, and shifts the relevant eigenvalues by a real common amount.

**Dependencies.** M10, M13, M18.

**Source.** [Generator translation](DAVIES_BRIDGE.md#translate-the-generator) · [Full lower bound](../science/exact-state-count.md).

### M20 The state-count lower bound

**Question.** How many internal states are forced by the observed gap and frequency?

**Target and connection.** Apply the sector bound to the shifted block and bound its damping by the measured pole gap. Recover the timestamp threshold and explain why a separated frequency with zero gap excludes every finite autonomous Markov arrival model. For full-period bins, determine when a negative initial density forces a nonreal generator pair and use the three-state trace inequality to test the shortest compatible frequency.

**Dependencies.** M15, M17–M19.

**Source.** [Minimum timestamp count](../science/exact-state-count.md) · [Davies Eq. (6)](https://arxiv.org/pdf/1001.1693v1#page=6) · [Full-period lower bound](../science/full-period-bins.md#lower-bound-with-persistent-hidden-state).

### M21 Three real poles

**Question.** How can three exponential stages reproduce the law when all poles are real?

**Target and connection.** Factor the normalized transform into three positive-rate exponential transforms, allowing repeated rates. At critical drive with perfect detection, the single pole has order three, which forces three dimensions. Then use the two-phase Coxian in Lindqvist §2.3.1 to compare early exit with a compulsory second phase. In the full-period example, derive the first-phase click rate exactly.

**Dependencies.** M06–M07, M11, M14–M16.

**Source.** [Three-state timestamp construction](../science/exact-state-count.md) · [Critical-drive example](DAVIES_BRIDGE.md#work-through-the-critical-drive) · [Lindqvist §2.3.1 and the Coxian gap example](PHASE_TYPE_BRIDGE.md#work-through-the-two-state-coxian).

### M22 The required output shape

**Question.** What must a positive classical realization reproduce in the oscillatory case?

**Target and connection.** Identify the exponential envelope and the sine and cosine coefficients of the waiting density. The density and its initial slope vanish at zero, which shapes the choice of arrival output at early states.

**Dependencies.** M04, M07, M15.

**Source.** [Density and realizing output](../science/exact-state-count.md).

### M23 A complex eigenvector on a directed cycle

**Question.** How does a cycle edge set one step of a complex eigenvector?

**Target and connection.** Rewrite the eigenvector equation at a state as a multiplicative relation between that state and its successor. A positive holding rate restricts that multiplier to a ray from the complex point 1.

**Dependencies.** M10, M13, M20, M22.

**Source.** [Variable-rate directed cycle](../science/exact-state-count.md).

### M24 Closing the directed cycle

**Question.** How can the multipliers complete a full turn and return to unit modulus?

**Target and connection.** Use the first angle, common intermediate angles, and last angle to impose a full turn. Vary the intermediate and last angles at fixed total angle until the modulus product is one. The integer count from the lower bound supplies enough vertices for this choice.

**Dependencies.** M20, M23.

**Source.** [Cycle closure argument](../science/exact-state-count.md).

### M25 Nonnegative arrival output

**Question.** Why is the proposed output a valid list of nonnegative rates after normalization?

**Target and connection.** Bound the partial products by the unit disk and keep their phases outside the arc that would give a negative output. The first two states have zero output, in line with the zero initial density and slope. In the full-period four-state model, check the three cycle output rates after adding a sine correction that is zero at every bin edge.

**Dependencies.** M22–M24.

**Source.** [Timestamp output positivity](../science/exact-state-count.md) · [Four-state full-period simulator](../science/full-period-bins.md#four-state-simulator).

### M26 Normalizing the simulator

**Question.** How does a positive realization become a classical arrival process?

**Target and connection.** Build a positive vector from the integrated output and use it to rescale the internal masses. The transformed generator has precisely the exit-rate deficit required by probability conservation. Reset on exit yields the full renewal law.

**Dependencies.** M10–M12, M24–M25.

**Source.** [Positive realization and restart](../science/exact-state-count.md).

### M27 Background events in the simulator

**Question.** How can the classical model add unlabelled Poisson background events without another internal state?

**Target and connection.** Represent each background count as a recorded event that leaves the hidden state in place. Its independent constant hazard shifts the no-click generator by a scalar and leaves the proof of minimality applicable to the combined process.

**Dependencies.** M17, M20, M26.

**Source.** [Classical arrival model with background](../science/exact-state-count.md).

### M28 State counts near perfect detection

**Question.** Why does the minimum grow rapidly as an underdamped detector approaches perfect efficiency?

**Target and connection.** Expand the largest real root at small missed-photon fraction. The frequency tends to a positive constant while the pole gap closes linearly. Explain why the state count and the peak total classical event rate both diverge. Use the examples to connect those resource bounds to concrete efficiencies.

**Dependencies.** M14–M15, M20, M26.

**Source.** [Efficiency asymptotics](../science/exact-state-count.md) · [Finite verification](../verification/README.md).

### M29 Evidence from finite windows

**Question.** What can a fixed set of measured empty-window probabilities certify?

**Target and connection.** Relate the five-window test to the recurrence obeyed by three-state classical models. Explain why its explicit margin supports a finite-confidence test with independent stationary runs. A separate closure argument gives existence of a positive margin at each fixed subthreshold budget.

**Dependencies.** M09–M10, M16–M20.

**Source.** [Finite timing and evidence](../science/finite-timing.md).

### M30 One account of the result

**Question.** Why does an optical waiting law determine an exact classical state count?

**Target and connection.** Trace the argument from resonant drive to the three visible poles, through the classical sector bound and the realizing simulator. Identify the role of stationary observation and independent background events. Explain why phase-type order in Lindqvist §2.2 refers to one continuous distribution. Compare that order with the minimum over all continuous models matching the same full-period bin probabilities, and explain why the two minima can differ.

**Dependencies.** M14–M29.

**Source.** [Scientific overview](../science/README.md) · [Lindqvist §2.2 and the sampled-law comparison](PHASE_TYPE_BRIDGE.md#compare-the-two-representation-problems) · [Reproduction](../verification/README.md).

## Apply the final milestone

**Contrast a count law with a single probability.** For γ = 2, Ω² = 13/8, η = 19/26 and zero dark counts, x = 1/2 yields g = 3/4 and b = √13/4. Then ceil(π/arctan(g/b)) = 5. The one-window count law forces five states, although a Poisson process of rate −ln Pr(no clicks)/T matches its void probability with one. Explain why evaluating the generating function only at zero loses information.

[Full derivation](../science/extension.md) · [Overview](../README.md)

## Compare observation clocks

Compare a clock supported on zero, one and two time steps with an unbounded Poisson clock. Locate the step in the large-z proof that needs a growing exponential separation.

[Compare with the derivation](../science/random-clock.md) · [Reproduce a finite case](../verification/check_random-clock.py)
