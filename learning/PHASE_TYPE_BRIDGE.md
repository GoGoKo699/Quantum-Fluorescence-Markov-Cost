# From phase-type waiting laws to fluorescence bins

The educational anchor is **Bo Henry Lindqvist, _Phase-type models for competing risks, with emphasis on identifiability issues_**, *Lifetime Data Analysis* **29**, 318–341 (2023). Read §§2.1–2.3.1 on absorption times, representation order, and Coxian chains. The passages below use a single absorbing state for one interarrival gap. [Publisher full text](https://doi.org/10.1007/s10985-022-09547-7)

| Reading | What to derive |
| --- | --- |
| §2.1, Eqs. (1)–(4) | Read the transient matrix and its exit column as the silent dynamics and click rates. Obtain the density and survival from the same matrix exponential. |
| §2.2, Eq. (6) and Example 1 | Relate transform poles to observable decay modes. Identify why two distinct hidden states can produce an exponential waiting law. |
| §2.3.1, Eq. (10) and Fig. 1 | Follow the two possible transitions out of the first phase in a two-state Coxian. Compute the chance of continuing to phase two and the density at time zero. |

## Read the transient generator

Lindqvist writes the initial row as $`\mathbf p'`$ and the transient generator as $`\mathbf Q`$. In the [full-period fluorescence proof](../science/full-period-bins.md) the corresponding objects are $`\alpha`$ and the no-click matrix $`T`$. Its exit column $`-T\mathbf 1`$ records the click rate in each state. The survival and density are

```math
S(t)=\alpha e^{Tt}\mathbf 1,\qquad
f(t)=\alpha e^{Tt}(-T\mathbf 1).
```

These formulas describe one gap starting from the hidden distribution at a detected click. They apply even when the preceding record influences that distribution. Resetting to the same state after every counted exit gives a renewal process. The recorded bin $`j`$ has probability $`S(j\Delta)-S((j+1)\Delta)`$ when the elapsed time falls in $`[j\Delta,(j+1)\Delta)`$.

## Work through the two-state Coxian

Use the unit conventions of the [second reference case](../science/full-period-bins.md#requested-parameter-checks). The two waiting-law rates visible at the bin edges are $`q=1/2`$ and $`h=5/4`$, and the coefficient of the slower exponential is $`A=11/7`$. Begin in the phase of total rate $`h`$. A silent transition into the rate-$`q`$ phase has rate $`(h-q)A=33/28`$. The other way to leave the first phase is a counted click at rate $`h-(h-q)A=1/14`$. A click in either phase resets the simulator.

Writing $`\alpha=(1,0)`$, multiply the transient semigroup by $`\mathbf 1`$ to recover

```math
S(t)=\frac{11}{7}e^{-t/2}-\frac{4}{7}e^{-5t/4}.
```

Check that $`-S'(0)=1/14`$ equals the first-phase click rate. Then repeat the derivative calculation for the first reference case, where the continuation rate suggested by the same calculation exceeds the first phase’s total rate. The four-state model repairs the density between bin edges with a sine term that vanishes at the edges.

## Compare the two representation problems

Lindqvist §2.2 defines phase-type order for a fixed continuous waiting distribution. The fluorescence bin problem asks for the least number of states among continuous models that agree at the sampled times. The sampled multipliers are eigenvalues of $`e^{T\Delta}`$. At a full period the two complex fluorescence poles have the same sampled multiplier, and a sine with angular frequency $`\pi/\Delta`$ vanishes at every bin edge. Those identities make it possible to use a counted-reset simulator whose waiting density differs from the fluorescence density within a bin.

Work through the [full-period proof](../science/full-period-bins.md) alongside [M11, M16, M20, M21, M25, and M30](MILESTONES.md#m11-absorption-and-restart). The [Davies bridge](DAVIES_BRIDGE.md) explains the separate spectral argument for exact timestamps. The [sister project](https://github.com/GoGoKo699/Quantum-Waiting-Time-Aliasing) uses elapsed bins with recorded click labels.
