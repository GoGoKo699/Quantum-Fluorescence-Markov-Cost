# From Markov generators to fluorescence timestamps

Imagine opening a photon counter at a randomly chosen instant and asking how often the display stays blank for a duration $`t`$. Repeat at several durations. The empty-window probability records the dynamics of the source even though the detector only reports click times. The project uses this observable to count the minimum hidden states of an autonomous classical simulator.

The educational anchor is **E. B. Davies, *Embeddable Markov Matrices***, *Electronic Journal of Probability* **15**, 1474–1486 (2010). Use the author's version dated January 11, 2010 for the section and PDF page references below. [Open author copy](https://arxiv.org/pdf/1001.1693v1) · [Version of record](https://doi.org/10.1214/EJP.v15-733)

## Targeted reading

| Anchor location | What to bring to the project |
| --- | --- |
| [§1, PDF pp. 1–2](https://arxiv.org/pdf/1001.1693v1#page=1) | A conservative generator has nonnegative off-diagonal entries and zero row sums. Its exponential is stochastic at every nonnegative time. |
| [§2, proof of Lemma 2, PDF p. 4](https://arxiv.org/pdf/1001.1693v1#page=4) | A scalar shift makes the generator entrywise nonnegative. The exponential series then preserves nonnegativity and exhibits positive weight on reachable paths. |
| [§2, Lemma 8 and Theorem 9, PDF p. 6](https://arxiv.org/pdf/1001.1693v1#page=6) | A conservative finite-state generator can have oscillatory modes, but their frequencies are limited by their damping and the state count. Use the continuous-time generator inequality in Eq. (6). |

The [milestone map](MILESTONES.md) places these readings alongside the optical, probabilistic and constructive steps. The [scientific account](../science/README.md) gives the model assumptions and full arguments.

## Translate the generator

Davies's $`B`$ is a conservative generator. In a classical arrival model the matrix $`D_0`$ acts while the detector stays silent, so its row sums can be negative. The missing probability corresponds to clicks, encoded by the nonnegative matrix $`D_1`$. The sum $`D_0+D_1`$ is conservative and gives the evolution when the click record is ignored.

Starting from the stationary row distribution $`\boldsymbol\pi`$, the expression

```math
\boldsymbol\pi e^{D_0t}
```

gives the hidden-state masses that survive a silent window.

Summing those masses gives the observable empty-window probability $`V(t)`$. A pole of its Laplace transform must occur among the eigenvalues of $`D_0`$. Its coefficient is determined by the starting distribution and the final sum, so a hidden eigenvalue can be absent from the observable.

For a reachable irreducible block $`A`$ of $`D_0`$, choose its positive Perron right vector $`h`$ and real Perron eigenvalue $`r`$. Then

```math
\operatorname{diag}(h)^{-1}(A-rI)\operatorname{diag}(h)
```

is conservative. Apply Davies's inequality to a complex eigenvalue after this shift. If the resulting eigenvalue is $`-u+iv`$, a block with $`m`$ states satisfies

```math
|v|\le u\cot(\pi/m).
```

The shift compares the oscillation with the slowest decay of its own block. Positivity and reachability imply that this slow decay cannot sit farther right than the measured leading real pole. Those two facts convert the observed pole gap into a bound on the hidden state count. See the [converse and construction](../science/exact-state-count.md).

## Work through the critical drive

Take radiative decay $`\gamma=2a`$, drive $`\Omega=a>0`$, and perfect detection. The Laplace transform of the interarrival density is

```math
W(s)=\left(\frac{a}{s+a}\right)^3.
```

One exponential stage of rate $`a`$ contributes a factor $`a/(s+a)`$. Three sequential stages reproduce the full interarrival distribution. A click on finishing the third stage starts the next stage sequence. The wait survival is $`e^{-at}(1+at+(at)^2/2)`$, and its mean is $`3/a`$. A window opened at a stationary time has residual survival

```math
V(t)=e^{-at}\left(1+\frac{2at}{3}+\frac{(at)^2}{6}\right).
```

It retains a pole of order three at $`-a`$. A model with fewer than three internal states cannot carry a pole of this order. Independent Poisson dark counts of rate $`d`$ multiply the stationary void by $`e^{-dt}`$, so the pole moves to $`-a-d`$ with the same order. [Optical model](../science/model.md) · [Classical state count](../science/exact-state-count.md)

## Follow the steps supplied by the project

Above the critical drive, the waiting transform can have a real pole and a complex pair. The project derives these poles from quantum no-click dynamics and independent thinning. A stationary window recovers the same pole locations, and independent background clicks shift them together. The gap and frequency therefore survive even when individual dark clicks cannot be identified.

The conservative spectral sector supplies a necessary state count. To attain it, the project builds a variable-rate directed cycle with the required complex mode, chooses a nonnegative arrival output, and rescales the hidden masses into a valid no-click generator. The upper bound then gives a simulator for the full point process. [Construction and operating scope](../science/exact-state-count.md)

The exact state count concerns equality of time-stamped point-process laws. A separate calculation gives a finite-window test for specific parameters and explains how its precision and sampling assumptions enter. [Finite timing and evidence](../science/finite-timing.md)
