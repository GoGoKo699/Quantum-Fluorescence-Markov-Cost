# The fluorescence record

A resonantly driven two-level emitter is observed through a photon counter. The physical parameters are the spontaneous decay rate $`\gamma>0`$, Rabi frequency $`\Omega>0`$, and independent registration efficiency $`0<\eta\leq 1`$. We assume there is no extra relaxation or dephasing. An independent homogeneous Poisson process of rate $`d\geq 0`$ may add dark counts. The observation consists of the exact stationary arrival times, with signal and dark counts unlabelled.

The classical resource is the number of persistent states in an autonomous, time-homogeneous Markov arrival process that reproduces the full observed point process. A state can have a silent transition, an arrival accompanied by a transition, or an arrival that leaves its state unchanged. The rates are finite and may depend on the physical parameters. The minimum is a representational quantity for each parameter setting, regardless of whether an observer knows $`d`$.

## From a two-level emitter to a renewal law

In the rotating frame, the ground and excited amplitudes between spontaneous emissions satisfy

$$
\dot c_g=-i\frac{\Omega}{2}c_e,
\qquad
\dot c_e=-i\frac{\Omega}{2}c_g-a c_e,
\qquad a=\frac{\gamma}{2}.
$$

A spontaneous emission resets the emitter to the ground state. For the next waiting interval, $`c_g(0)=1`$ and $`c_e(0)=0`$. With $`B=\Omega^2-a^2`$ and $`k=a\Omega^2`$, the next-emission density is $`w_1(t)=\gamma\lvert c_e(t)\rvert^2`$ and its Laplace transform is

$$
w_1(t)=k e^{-at}\frac{1-\cos(\sqrt B\,t)}{B},
\qquad
W_1(s)=\frac{k}{(s+a)^3+B(s+a)}.
$$

When $`B<0`$ the cosine becomes a hyperbolic cosine with argument $`\sqrt{-B}\,t`$. The quotient in the density is then $`(\cosh(\sqrt{-B}\,t)-1)/(-B)`$. At $`B=0`$ its continuous limit is $`t^2/2`$.

Both registered and missed physical emissions reset the emitter. The time between consecutive registered signal events is the sum of a geometrically distributed number of independent physical emission intervals. Its density $`w_\eta`$ therefore has transform

$$
W_\eta(s)=\frac{\eta W_1(s)}{1-(1-\eta)W_1(s)}
=\frac{\eta k}{(s+a)^3+B(s+a)-(1-\eta)k}.
$$

The registered signal is a renewal process with mean interval $`-W_\eta'(0)`$ and intensity

$$
\lambda_\eta=\frac{\eta k}{3a^2+B}=\frac{\eta a\Omega^2}{\Omega^2+2a^2}.
$$

## Waiting poles

Let $`x`$ be the largest real root of $`x^3+Bx=(1-\eta)k`$. For $`\eta<1`$ there is exactly one positive root. Evaluating the cubic at $`a`$ shows that this root is below $`a`$. For $`\eta=1`$, the largest root is $`x=\sqrt{-B}`$ when $`B<0`$ and $`x=0`$ when $`B\geq 0`$. In all cases $`r_0=x-a<0`$.

Factoring out $`s-r_0`$ leaves a quadratic. Write

$$
g=\frac{3x}{2},\qquad b^2=B+\frac{3x^2}{4}.
$$

If $`b^2>0`$, the other two poles are $`r_0-g\pm ib`$. Otherwise they are real, possibly repeated. All real poles are negative since $`r_0`$ is the largest real one. The numerator is a nonzero constant throughout the assumed parameter range, so every denominator root is a pole with its stated multiplicity.

For $`\Omega>a`$ and imperfect detection, the real pole lies strictly to the right of the oscillatory pair. Perfect detection gives $`g=0`$ and $`b=\sqrt B>0`$. The exact cost will depend on the ratio of this real-part gap to the oscillation frequency.

## An observable that survives dark counts

For a stationary point process, let $`V(t)`$ be the probability of no arrivals in an interval of length $`t`$. If $`S_\eta`$ is the signal waiting-time survival function, the stationary renewal construction gives

$$
V_\eta(t)=\lambda_\eta\int_t^\infty S_\eta(u)\,du.
$$

In a random-time observation, intervals are length biased. Conditional on an interval of length $`u`$, the forward waiting time is uniform from zero to $`u`$. The formula follows by averaging this residual time. In particular $`V_\eta''(t)=\lambda_\eta w_\eta(t)`$. Two integrations from infinity preserve each nonzero exponential rate and its polynomial degree, so $`V_\eta`$ retains all waiting poles with their multiplicities. Independence of the dark counts gives the void probability of the unlabelled record as

$$
V_{\eta,d}(t)=e^{-dt}V_\eta(t).
$$

Every rate is shifted by $`-d`$, and real-part gaps and oscillation frequencies are preserved. This observation supports a lower bound for the unlabelled stream directly. The construction in the [exact state count](exact-state-count.md) then matches that bound for the full point process.
