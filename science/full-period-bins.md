# Exact classical state count for full-period fluorescence bins

Consider a resonantly driven two-level emitter with radiative decay rate $`\gamma=2a>0`$, Rabi frequency $`\Omega>0`$ and independent detection efficiency $`0<\eta\leq1`$. There are zero dark counts. The gap clock starts at a detected click and the completed elapsed gap $`t`$ is assigned the label $`\lfloor t/\Delta\rfloor`$. The recorded sequence begins at a detected click.

Let $`x`$ be the largest real root of $`x^3+(\Omega^2-a^2)x=(1-\eta)a\Omega^2`$. For a complex waiting-pole pair define

```math
q=a-x>0,\quad g=3x/2,\quad h=q+g,\quad b^2=\Omega^2-a^2+3x^2/4>0.
```

The poles are $`-q`$ and $`-h\pm ib`$. Take a whole number of periods per bin, $`b\Delta=2\pi m`$ with integer $`m\geq1`$, and write $`\nu=2\pi/\Delta=b/m`$. Then the exact number of states is

| Condition | States |
| --- | ---: |
| $`g=0`$ | 1 |
| $`g>0`$ and $`b^2\geq gh`$ | 2 |
| $`g>0`$, $`b^2 \lt gh`$ and $`\nu\leq g/\sqrt3`$ | 3 |
| $`g>0`$, $`b^2 \lt gh`$ and $`\nu>g/\sqrt3`$ | 4 |

The lower bound allows arbitrary hidden state across clicks. Each upper bound uses a counted reset and therefore reproduces the full sequence of binned gaps.

## Fluorescence gap and the sampled survival

Every physical fluorescence emission resets the emitter. Independent missed detections give a geometric sum of physical waits, so detected gaps are independent and identically distributed. The fluorescence waiting transform factors as

```math
W(s)=\frac{q(h^2+b^2)}{(s+q)((s+h)^2+b^2)}.
```

The numerator follows by normalizing $`W(0)=1`$. Define $`A=(h^2+b^2)/(g^2+b^2)`$ and $`K=qA`$. Partial fractions give the continuous density and its full-period samples as

```math
\begin{aligned}
f(t)&=K e^{-qt}-K e^{-ht}(\cos bt+(g/b)\sin bt),\\
S_j&=Ae^{-qj\Delta}-(A-1)e^{-hj\Delta}.
\end{aligned}
```

In particular, integrating the oscillation from a bin edge gives coefficient $`K(h+g)/(h^2+b^2)=A-1`$. The bin probabilities are $`S_j-S_{j+1}`$ for $`j\geq0`$. Set

```math
S_R(t)=A e^{-qt}-(A-1)e^{-ht},\qquad
f_R(0)=-S_R'(0)=h-gA=K\frac{b^2-gh}{h^2+b^2}.
```

The sign of this derivative decides whether the two real decay rates suffice. When $`g=0`$ the two decay rates coincide and $`S_j=e^{-qj\Delta}`$, which is the gap law of one Poisson state.

## Lower bound with persistent hidden state

For any autonomous Markov arrival process take the hidden-state row law $`\alpha`$ just after the initial observed click and let $`T`$ be its no-click subgenerator. The marginal survival is $`\alpha e^{Tj\Delta}\mathbf1`$. This identity holds for any post-click law, including one determined by a history-dependent internal state. A simulator matching the joint binned record must in particular match this marginal.

For $`g>0`$, the two nonzero, distinct sampled exponential coefficients force both $`e^{-q\Delta}`$ and $`e^{-h\Delta}`$ to be eigenvalues of $`e^{T\Delta}`$. For example, both are poles in the generating function of the sampled sequence, after inversion of the generating variable. One state therefore fails.

If $`T`$ has only real eigenvalues, its continuous survival is a finite linear combination of $`t^k e^{rt}`$ for real $`r`$. Exponentiation on the real line is injective, and the sequences $`j^k z^j`$ for distinct positive bases $`z`$ and their distinct polynomial degrees are linearly independent, as seen from the distinct poles and pole multiplicities of their generating functions. Consequently the only such continuous survival with these samples is $`S_R(t)`$. When $`f_R(0)<0`$, this is incompatible with a Markov arrival process, whose density at zero is $`\alpha(-T\mathbf1)\geq0`$.

With at most three states a nonreal conjugate pair leaves just one real eigenvalue. The two distinct observed positive multipliers must be furnished by the pair and the real eigenvalue. Every Metzler matrix has a real eigenvalue at its spectral abscissa, by applying Perron–Frobenius after a scalar shift. Thus the pair has real part $`-h`$ and imaginary part $`\omega_*`$ with $`|\omega_*|\geq\nu`$, and the real eigenvalue is $`-q`$. The matrix $`L=T+qI`$ has eigenvalues $`0,-g\pm i\omega_*`$. Since its off-diagonal entries are nonnegative,

```math
2(g^2-\omega_*^2)=\mathrm{tr}(L^2)
\geq\sum_i L_{ii}^2
\geq\frac{(\mathrm{tr}L)^2}{3}=\frac{4g^2}{3}.
```

This requires $`\nu\leq g/\sqrt3`$. A four-state generator has room for a different mechanism. Its two visible decay modes can both be real while a separate conjugate pair contributes zero at every bin edge.

## Two-state Coxian simulator

Start in a phase of total rate $`h`$. The silent transition to a second phase has rate $`gA`$, so the first-phase click rate is $`h-gA\geq0`$. The second phase clicks at rate $`q`$. Each click returns to the first phase. This chain has survival $`S_R`$, since its survival starting in phase one is $`e^{-ht}+(gA/g)(e^{-qt}-e^{-ht})`$.

## Three-state simulator

For $`0<\nu\leq g/\sqrt3`$, take a directed three-cycle with consecutive rates

```math
u,u,2g-2u,\qquad u=(2g-\sqrt{g^2-3\nu^2})/3.
```

Its conservative generator $`Q`$ has nonzero eigenvalues $`-g\pm i\nu`$, as follows from the sum and pairwise-product sum of the three rates. In the positive linear representation $`B=Q-qI`$ start in the first cycle state and use a nonnegative output column $`r=(0,0,q(h^2+\nu^2)/u^2)^\mathsf T`$. The first-to-third entry of $`(sI-B)^{-1}`$ has numerator $`u^2`$, so the resulting density has transform $`q(h^2+\nu^2)/[(s+q)((s+h)^2+\nu^2)]`$. The output column $`q\mathbf1`$ in the same matrix gives an exponential of rate $`q`$.

Set $`A_\nu=(h^2+\nu^2)/(g^2+\nu^2)`$. Because $`\nu\leq b`$ and $`h>g`$, $`A_\nu\geq A>1`$. Mix the two output columns with respective weights $`(A-1)/(A_\nu-1)`$ and its complement. Both densities integrate to one and the mixed survival samples are exactly $`S_j`$, since $`\nu\Delta=2\pi`$. The positive diagonal transformation described below gives a three-state reset process.

## Four-state simulator

For $`b^2 \lt gh`$ and $`\nu>g/\sqrt3`$, set

```math
\begin{aligned}
M&=gA-h>0,\quad\omega=\nu/2=\pi/\Delta,\quad c=q+\sqrt{3}\omega,\\
S_4(t)&=S_R(t)-\frac{M}{\omega}e^{-ct}\sin(\omega t).
\end{aligned}
```

The correction vanishes at every bin edge, and $`f_4=-S_4'`$ satisfies $`f_4(0)=0`$. We realize $`f_4`$ as a rate-$`h`$ exponential stage followed by a three-state cycle. The required density for the second stage is

```math
\begin{aligned}
r_4(t)&=\frac{f_4'(t)+h f_4(t)}{h}\\
&=\frac{K g}{h}e^{-qt}+\frac{M}{h}e^{-ct}
\left[(h-2c)\cos(\omega t)+\frac{c^2-ch-\omega^2}{\omega}\sin(\omega t)\right].
\end{aligned}
```

Let $`Q`$ be an equal-rate directed three-cycle with each edge of rate $`2\omega/\sqrt3`$. The shifted matrix $`B=Q-qI`$ has eigenvalues $`-q,-c\pm i\omega`$. On the cycle the angle at index $`j=0,1,2`$ is $`\phi_j=2\pi j/3`$. Taking the output entries to be $`Kg/h`$ plus $`M/h`$ times the cosine and sine expression above evaluated at angle $`\phi_j`$ produces $`r_4`$ from state $`j=0`$. This follows by applying the semigroup to the eigenvector $`(e^{i\phi_j})_j`$.

For positivity divide the output entries by $`M/h`$. In order, the three results are

```math
X-q+g-\sqrt3\nu,\qquad
X+2q-2g+\sqrt3\nu-\sqrt3 qg/\nu,\qquad
X-q+g+\sqrt3 qg/\nu,
```

where $`X=Kg/M=g(h^2+b^2)/(gh-b^2)>h+b^2/g\geq h+\nu^2/g`$. With $`z=\nu/g>1/\sqrt3`$ the first entry is bounded below by $`g(z^2-\sqrt3z+2)>0`$. The second is bounded below by $`q(3-\sqrt3/z)+g(z^2-1+\sqrt3z)>0`$, since both terms are nonnegative over this range and the second is strictly positive. The last entry is positive from $`X>h`$.

The output therefore gives a positive density. Its integral is one since $`f_4(0)=0`$, $`S_4(0)=1`$ and $`S_4`$ and $`f_4`$ decay to zero. Convolution with the exponential stage yields $`f_4`$ by the defining first-order differential equation for $`r_4`$. Every click resets to the initial exponential stage.

### Turning a positive output into click rates

In both cycle constructions, let $`r`$ be the positive or nonnegative output column and $`H=(-B)^{-1}r`$. Irreducibility of the cycle and a nonzero output imply that $`H`$ is strictly positive. The integral of the waiting density gives $`H_0=1`$ at the designated cycle start. Let $`D`$ be the diagonal matrix with diagonal $`H`$. The no-click matrix $`D^{-1}BD`$ has nonnegative off-diagonal rates and row sums equal to $`-D^{-1}r`$. Use $`D^{-1}r`$ as the vector of counted exit rates. If an exponential stage precedes the cycle, finishing that stage is silent and enters the cycle start. Every counted exit returns to the initial state of the complete simulator. This leaves no need for a running bin clock in the generator and gives independent output gaps.

## Requested parameter checks

At $`a=1`$, both cases have $`x=1/2`$, $`q=1/2`$, $`g=3/4`$ and $`h=5/4`$.

- For $`\Omega^2=5/4`$ and $`\eta=4/5`$, $`b^2=7/16`$, $`A=2`$ and $`f_R(0)=-1/4`$. At $`\Delta=8\pi/\sqrt7`$ the samples are $`2e^{-j\Delta/2}-e^{-5j\Delta/4}`$. Since $`\nu=b>g/\sqrt3`$, the minimum is four. The four-state formula uses an initial stage of rate $`5/4`$ followed by the three-cycle whose edge rates before the diagonal transform are $`\sqrt{21}/12`$. Its survival is $`S_R(t)-(2/\sqrt7)e^{-(1/2+\sqrt{21}/8)t}\sin(\sqrt7 t/8)`$.
- For $`\Omega^2=2`$ and $`\eta=11/16`$, $`b^2=19/16`$, $`A=11/7`$ and $`f_R(0)=1/14`$. At $`\Delta=8\pi/\sqrt{19}`$ the samples are $`(11/7)e^{-j\Delta/2}-(4/7)e^{-5j\Delta/4}`$. The first-phase click rate is $`1/14`$, its silent transition rate is $`33/28`$, and the second-phase click rate is $`1/2`$. The minimum is two.

As a strict reduction from the exact-timestamp cost, $`a=1`$, $`\Omega^2=13/8`$ and $`\eta=19/26`$ give $`b=\sqrt{13}/4`$, $`g=3/4`$ and $`f_R(0)=-1/22`$. The timestamps require five states by the fluorescence spectral result. Whole-period bins of width $`8\pi/\sqrt{13}`$ require exactly four. At a width of three full periods the same parameters require exactly three.

The reduction can be arbitrarily large. Set $`a=1`$ and choose $`0 \lt x<1`$, $`b^2=3x/4`$, $`\Omega^2=1+3x(1-x)/4`$ and $`\eta=1-x^2(3+x)/(4\Omega^2)`$. Then $`b^2 \lt gh`$ and $`b>g/\sqrt3`$. One-period binning costs exactly four states while the timestamp count $`\lceil\pi/\arctan(\sqrt{3x})\rceil`$ diverges as $`x`$ decreases to zero.

## Sources and scope

- [Quantum Fluorescence Markov Cost, waiting model](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/b1f612be3dc852b05e9d4761165ef6b157caf46a/science/model.md) supplies the detected fluorescence waiting transform and its poles. Its exact-timestamp theorem supplies the comparison bound.
- [Quantum Waiting-Time Aliasing, observation rules and exact state count](https://github.com/GoGoKo699/Quantum-Waiting-Time-Aliasing/blob/08f08804f8c1ba7e3f2910993913d1563f9d832a/science/exact-state-count.md) supplies the elapsed-bin and spectral-mapping strategy for a separate marked record. The fluorescence samples require a different positivity argument and the additional sine mode.
- [Carmichael, Singh, Vyas and Rice, Phys. Rev. A 39, 1200 (1989)](https://doi.org/10.1103/PhysRevA.39.1200) derives physical photoelectron waiting statistics.
- [Lindqvist, Lifetime Data Analysis 29, 318–341 (2023), §§2.1–2.3.1](https://doi.org/10.1007/s10985-022-09547-7) gives the phase-type survival and density framework and Coxian models.

The theorem concerns full-period bins of independently registered resonance fluorescence with no dark counts, with each bin applied to the elapsed gap from its preceding detected click. It is scoped to the sequence of elapsed-bin labels beginning at a click. It does not impose the quantum mean of the continuous gaps on a simulator, since that mean is not an observable of the stated binned record.
