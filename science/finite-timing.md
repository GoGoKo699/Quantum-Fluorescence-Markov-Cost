# A finite test from stationary void probabilities

An exact state count concerns the entire timestamp law. Five specified time windows already separate an underdamped emitter from every autonomous classical model with at most three hidden states. For each fixed budget below the exact count, finitely many windows also give a positive separation.

## Observable and clock

Open a window of length $`t`$ at a stationary time and score one if it contains no recorded clicks. The mean score is the stationary void probability $`V(t)`$. Choose the window origins independently of the point record. This requires stationarity but does not require identifying whether any click came from the emitter or the detector background.

Use $`a=\gamma/2`$, drive $`\Omega>a`$, efficiency $`0<\eta\leq1`$ and independent dark-count rate $`d\geq0`$. Write the three poles of the detected signal waiting density as $`r_0`$ and $`r_\pm=r_0-g\pm ib`$, and write $`A_j`$ for their density coefficients. The signal rate is $`\lambda_\eta`$. The stationary residual time of the renewal source has survival $`\lambda_\eta\int_t^\infty S(u)\,du`$, where $`S(t)`$ is the survival after a detected signal click. Independence of the dark process gives

$$
V(t)=\sum_{j=0,+,-}c_j e^{(r_j-d)t},
\qquad c_j=\frac{\lambda_\eta A_j}{r_j^2}.
$$

All three coefficients are nonzero. The common shift by $`-d`$ leaves $`g`$ and $`b`$ unchanged. Sample at $`\Delta=\pi/(2b)`$ and write $`Q_j=e^{(r_j-d)\Delta}`$. Then $`Q_0>0`$ and $`Q_\pm=\pm iR`$, with $`R=|Q_+|>0`$.

For an autonomous classical Markov arrival process with $`n`$ states, the corresponding samples have the form $`u_k=\alpha P^k\mathbf 1`$, with $`P=e^{T\Delta}`$ and $`T`$ its no-click subgenerator. The row $`\alpha`$ is the initial hidden-state distribution. The test allows every such row, including one chosen without the stationarity constraint. Every sampled eigenvalue has modulus at most one because $`P`$ is substochastic.

## Five windows exclude three states

Set $`a_k=V(k\Delta)`$ for $`k=0,\ldots,5`$, where $`a_0=u_0=1`$ is known. Choose a common radius $`\rho>0`$ whose disks about the $`Q_j`$ are disjoint, with $`\rho<\min(Q_0,R)`$, such that

$$
\frac\pi2-\arcsin(\rho/R)>
\frac1{\sqrt3}\log\frac{Q_0+\rho}{R-\rho}.
$$

Such a radius exists because at $`\rho=0`$ the strict inequality is $`g/b<\sqrt3`$. Indeed $`g=3x/2`$ and $`b^2=\Omega^2-a^2+3x^2/4`$, with $`\Omega>a`$. Write $`W_{kj}=Q_j^k`$ for $`k=0,1,2`$, and set

$$
E_j=\frac{8}{|c_j|}\sum_{k=0}^2\big|(W^{-1})_{jk}\big|.
$$

The following positive bound is convenient for numerical evaluation. Put $`D_{jm}=|Q_j-Q_m|`$ and set

$$
\mathcal M(\rho)=\min_\ell
\frac{\rho\prod_{m\ne\ell}(D_{\ell m}-\rho)}
{\displaystyle\sum_j E_j\prod_{m\ne j}\frac{D_{\ell m}+\rho}{D_{jm}}}.
$$

Every autonomous classical model with at most three states has $`\max_{1\leq k\leq5}|a_k-u_k|\geq\mathcal M(\rho)`$. A model with fewer states can be padded with unreachable states.

To see the separation, suppose a three-state model fits these samples to error $`\epsilon<\mathcal M(\rho)`$. Its monic characteristic polynomial $`p`$ annihilates the classical samples by Cayley–Hamilton. Its coefficient absolute values sum to at most $`8`$ because its roots have modulus at most one. Applying the same recurrence to the target at shifts $`0,1,2`$, then inverting $`W`$, gives $`|p(Q_j)|\leq\epsilon E_j`$.

Let $`p_\star(z)=\prod_j(z-Q_j)`$. The difference $`p-p_\star`$ has degree at most two. Interpolate it from its three values $`p(Q_j)`$. On the circle of radius $`\rho`$ about $`Q_\ell`$, the interpolation bound is strictly less than $`|p_\star|`$ by the definition of $`\mathcal M(\rho)`$. Rouché's theorem therefore puts one root of $`p`$ in each disk.

The positive real root is the sampled Perron eigenvalue of the irreducible three-state block of $`T`$. A real Metzler matrix can have a nonreal pair only in a block of size at least three. The other two roots are conjugates, and the absolute imaginary part of their continuous-time generator eigenvalues is at least $`(\pi/2-\arcsin(\rho/R))/\Delta`$, even allowing logarithm aliases. The real-part gap to the Perron root is at most $`\log[(Q_0+\rho)/(R-\rho)]/\Delta`$. The three-state Markov spectral sector requires the former quantity to be at most $`1/\sqrt3`$ times the latter. The chosen radius contradicts this.

### Worked example

Set $`a=1`$, $`\Omega=4`$, $`\eta=0.8`$ and $`d=0.2`$. The waiting coefficients are $`A_j=\eta a\Omega^2/[3(r_j+a)^2+\Omega^2-a^2]`$, the residues of the waiting-time transform. This gives $`\Delta\simeq0.405120`$, $`Q_0\simeq0.670335`$ and $`R\simeq0.589060`$. The target void probabilities for $`k=1,\ldots,5`$ are approximately $`(0.663371,0.425607,0.287715,0.199484,0.132883)`$. A disk radius of $`0.20`$ gives a sector slack above $`0.75`$ radians and $`\mathcal M(0.20)>8\times10^{-5}`$. These five windows certify more than three states at that margin. The complete record at these parameters has an exact minimum of 39 states.

For a direct finite-confidence test, collect $`N`$ independent stationary windows at each of the five durations. If $`m`$ is a certified lower margin, accept consistency with the target when all five empirical void probabilities lie within $`m/2`$ of its predicted values. Hoeffding's inequality and a union bound give error probability at most $`10\exp(-Nm^2/2)`$ under the target and every fixed classical model with at most three states. The bound uses independent stationary runs. Overlapping windows in one trace do not supply independent scores.

## Positive separation at any fixed subthreshold budget

Fix $`n`$ below the exact state count, and keep the sampling interval above. Agreement at $`k=0,\ldots,n+2`$ is enough for a positive margin, though the following proof does not calculate it. Suppose a sequence of $`n`$-state models approaches these samples. Along a subsequence the probability rows and substochastic sampled matrices converge because they lie in compact sets. The limiting samples obey a recurrence of degree at most $`n`$. The target samples obey one of degree three. Their difference obeys the product recurrence and hence vanishes at every nonnegative integer by agreement on the first $`n+3`$ entries.

The continuous first-click laws along this subsequence are therefore tight. If a model has a positive probability of never clicking, that defect tends to zero because it is bounded by each of its void samples, whose limits decay to zero. Condition on eventual click when needed. The conditioned first-click time is phase type with at most $`n`$ transient states, by restricting to states with positive eventual-click probability and applying the associated diagonal similarity. Fixed-order phase-type laws are closed under weak convergence when an atom at time zero is allowed. A subsequential limit has the exact target void samples at every positive sampling time because a phase-type law has no atoms there. [O'Cinneide, *Triangular order of triangular phase-type distributions*](https://doi.org/10.1080/15326349308807279).

The three distinct sampled modes of the target then appear in the limit law. Its geometric tail bounds the Perron rate of every reachable no-click block by $`r_0-d`$. The complex sampled mode requires a generator frequency at least $`b`$, since $`b\Delta=\pi/2`$. The Markov spectral sector rules out $`n`$ states exactly as for continuous observation. A possible atom at zero does not affect either positive samples or the tail. Thus the assumed approximating sequence cannot exist. This argument gives a finite positive margin for each fixed budget and source, with no rate bound on the competitors.
