# Exact classical state count

For the stationary fluorescence model, let $`n_{\ast}`$ be the minimum number of internal states in a time-homogeneous Markov arrival process that exactly reproduces the unlabelled arrival times. For all finite independent Poisson dark-count rates $`d\geq 0`$,

$$
n_{\ast}=\begin{cases}
3, & 0<\Omega\leq \gamma/2,\\[2pt]
\infty, & \Omega>\gamma/2\text{ and }\eta=1,\\[2pt]
\left\lceil\dfrac{\pi}{\arctan(g/b)}\right\rceil,
& \Omega>\gamma/2\text{ and }0<\eta<1.
\end{cases}
$$

Here $`g`$ is the real-part gap between the real pole and the oscillatory pair, and $`b`$ is the positive imaginary frequency. Both are defined by the [waiting-time law](model.md#waiting-poles). The proof allows arbitrary silent transitions and same-state arrivals in the classical process. It places no renewal restriction on the competing process.

## Lower bound from the stationary void

Use row conventions for a classical Markov arrival process. Its silent matrix $`D_0`$ has nonnegative off-diagonal entries. Its arrival matrix $`D_1`$ is entrywise nonnegative, and $`D_0+D_1`$ is a continuous-time Markov generator. With stationary row law $`\pi`$ and ones column $`\mathbf 1`$, the void is $`\pi e^{D_0t}\mathbf 1`$. Its Laplace transform has denominator degree at most the number of states. The observed void has three poles counting multiplicity, which requires at least three states.

Suppose the detected-signal waiting law has a pair $`r_0-g\pm ib`$. The observed void has that pair shifted by $`-d`$. Restrict $`D_0`$ to states reachable from the support of $`\pi`$ by silent transitions. The restriction leaves the void unchanged. Its block triangular form shows that an accessible irreducible diagonal block $`C`$ has the eigenvalue $`r_0-g-d+ib`$. Write $`\kappa`$ for the Perron eigenvalue of $`C`$ and choose its positive right eigenvector $`h`$.

Entrywise nonnegativity of the silent semigroup makes this block visible at least at its Perron decay rate. After some fixed time $`\tau>0`$, a positive mass can reach a state of $`C`$ without an arrival. From that point, retaining only paths that stay in $`C`$ gives a lower bound on the void. The inequality

$$
e^{Cu}\mathbf 1\ \geq\ \frac{e^{\kappa u}}{\max_j h_j}\,h
\qquad (u\geq 0)
$$

holds componentwise because $`\mathbf 1\geq h/\max_j h_j`$ and $`e^{Cu}`$ is nonnegative. Consequently the void is bounded below by a positive constant times $`e^{\kappa t}`$ at large $`t`$. Since the observed void has maximal real rate $`r_0-d`$, this forces $`\kappa\leq r_0-d`$.

The similarity

$$
Q=\mathrm{diag}(h)^{-1}(C-\kappa I)\mathrm{diag}(h)
$$

is an irreducible Markov generator. Its eigenvalue from the oscillatory pole is $`-a_{\ast}+ib`$, with $`0\leq a_{\ast}=\kappa-(r_0-g-d)\leq g`$. A generator of order $`m`$ with such an eigenvalue satisfies

$$
\arctan(a_{\ast}/b)\geq \frac{\pi}{m}.
$$

Thus a pair with $`g=0`$ excludes every finite realization, while $`g>0`$ requires $`m\geq \pi/\arctan(g/b)`$. The state count is at least the size of this block.

### The generator sector bound

For completeness, let $`Qv=(-a_{\ast}+ib)v`$ and let $`K`$ be the convex hull of the complex coordinates of $`v`$. Stochasticity of $`e^{tQ}`$ implies $`e^{(-a_{\ast}+ib)t}K\subseteq K`$. A positive stationary distribution annihilates $`v`$ and expresses zero as a convex combination with all weights positive. Rotation invariance under this contraction excludes a collinear hull since $`b>0`$. Consequently zero is in the interior.

Take the $`\ell\leq m`$ vertices of $`K`$ counterclockwise, with radii $`R_j>0`$ and successive angular gaps $`\phi_j\in(0,\pi)`$. Their gaps sum to $`2\pi`$. The derivative of the contracted rotation of vertex $`j`$ must point into the inward half-plane of its outgoing edge. Computing that oriented cross product gives

$$
\frac{R_j}{R_{j+1}}\leq \cos\phi_j+\frac{a_{\ast}}{b}\sin\phi_j
=\frac{\cos(\phi_j-\delta)}{\cos\delta},
\qquad \delta=\arctan(a_{\ast}/b).
$$

All right-hand factors are positive because the radius ratios are positive. Their product is at least one. The arguments $`\phi_j-\delta`$ lie in $`(-\pi/2,\pi/2)`$, where $`\log\cos`$ is concave. Jensen's inequality bounds this product above by $`[\cos(2\pi/\ell-\delta)/\cos\delta]^\ell`$. Therefore $`|2\pi/\ell-\delta|\leq\delta`$, and $`\delta\geq\pi/\ell\geq\pi/m`$.

## Exact simulator when the poles are real

Write the three real poles as $`-\rho_j`$ with $`\rho_j>0`$. From $`W_\eta(0)=1`$, their product is $`\rho_1\rho_2\rho_3=\eta k`$. It follows that $`W_\eta`$ is the product of three exponential waiting transforms $`\rho_j/(s+\rho_j)`$. A chain of three exponential stages followed by a counted reset to stage one reproduces the renewal law. The same construction works when some or all of the rates coincide.

## Exact simulator when the poles form a damped pair

Assume $`g>0`$ and $`b>0`$, and set

$$
\alpha=2\arctan(g/b),\qquad n=\left\lceil\frac{2\pi}{\alpha}\right\rceil,
\qquad z=-g+ib.
$$

For each angular increment $`0<\phi<\arg z`$, define a positive cycle rate and a complex multiplier by

$$
u(\phi)=g+b\cot\phi,\qquad
m(\phi)=1+\frac{z}{u(\phi)}
=\frac{e^{i\phi}}{\cos\phi+(g/b)\sin\phi}.
$$

The allowed endpoint is $`\arg z=(\pi+\alpha)/2>\alpha`$. For $`0<\phi\leq\alpha`$, the multiplier has modulus at most one, with $`|m(\alpha)|=1`$.

Choose a first angle $`\alpha`$, $`n-2`$ equal middle angles $`\beta`$, and a last angle $`L`$, where

$$
\beta=\frac{2\pi-\alpha-L}{n-2},\qquad \alpha\leq L<\arg z.
$$

If $`n\alpha=2\pi`$, take all angles equal to $`\alpha`$. Otherwise start with $`L=\alpha`$. Then $`0<\beta<\alpha`$ and the product of the multiplier moduli is below one. As $`L`$ approaches $`\arg z`$, the last modulus diverges. The middle angles decrease and stay positive because $`\alpha+\arg z<2\pi`$. Their multipliers thus stay finite and nonzero. By continuity there is an interior $`L`$ at which the product modulus is one. The angle sum is $`2\pi`$, so the product of the complex multipliers is exactly one.

Index the states by $`j=1,\dots,n`$, with a cyclic edge from $`j`$ to $`j+1`$ at rate $`u(\phi_j)`$, and let $`Q`$ be the corresponding row generator. Define $`v_1=1`$ and $`v_{j+1}=m(\phi_j)v_j`$, with closure $`v_{n+1}=v_1`$. Then $`Qv=zv`$. Each $`v_j`$ with $`j\geq2`$ uses only angles at most $`\alpha`$ in its prefix product, so $`|v_j|\leq 1`$. Its unwrapped argument $`\psi_j`$ belongs to $`[\alpha,2\pi)`$.

Define an exit vector $`f`$ by

$$
f_j=\frac{\eta k}{g^2+b^2}
\left[1-\mathrm{Re}\left((1-ig/b)v_j\right)\right].
$$

To check positivity, on $`[\alpha,2\pi]`$ the bound $`\cos\psi+(g/b)\sin\psi\leq1`$ follows from $`\alpha=2\arctan(g/b)`$. If this expression is nonnegative, multiplying it by $`|v_j|\leq1`$ preserves the bound. If it is negative, its product with $`|v_j|`$ is nonpositive. At $`v_1=1`$ and $`v_2=e^{i\alpha}`$ the real part in brackets is exactly one, so $`f_1=f_2=0`$. At subsequent states the angle belongs to $`(\alpha,2\pi)`$, where the trigonometric bound is strict, and the exits are positive. This also holds for $`n=3`$.

Let $`A=Q+r_0 I`$. Since $`r_0<0`$, the column

$$
H=(-A)^{-1}f=\int_0^\infty e^{At} f\,dt
$$

is finite. It is componentwise positive because the cycle is irreducible and some entries of $`f`$ are positive. With $`e_1`$ the first coordinate column, the candidate density is

$$
e_1^{\mathsf T}e^{At}f
=\frac{\eta k}{g^2+b^2}e^{r_0t}
\left[1-\mathrm{Re}\left((1-ig/b)e^{zt}\right)\right].
$$

Writing $`p=s-r_0`$, its Laplace transform is

$$
\frac{\eta k}{g^2+b^2}
\left[\frac{1}{p}-\frac{p+2g}{(p+g)^2+b^2}\right]
=\frac{\eta k}{p((p+g)^2+b^2)}=W_\eta(s).
$$

In particular $`H_1=W_\eta(0)=1`$. Now take $`D=\mathrm{diag}(H)`$ and define the silent matrix and arrival matrix by

$$
D_0=D^{-1}AD,
\qquad t_{\mathrm{exit}}=D^{-1}f,
\qquad D_1=t_{\mathrm{exit}}e_1^{\mathsf T}.
$$

The matrix $`D_0`$ has nonnegative off-diagonal entries and $`D_0\mathbf 1=-t_{\mathrm{exit}}`$. The matrix $`D_0+D_1`$ is a generator with nonnegative off-diagonal rates and zero row sums. Each arrival resets the chain to state one. The resulting interarrival density from state one is $`e_1^{\mathsf T}e^{D_0t}t_{\mathrm{exit}}=e_1^{\mathsf T}e^{At}f`$ because $`H_1=1`$. The stationary version consequently reproduces the detected renewal stream.

## Dark counts, threshold, and divergence

To add the independent Poisson stream, replace $`D_0`$ by $`D_0-dI`$ and $`D_1`$ by $`D_1+dI`$. The added arrivals leave the state unchanged, and the hidden generator is preserved. This realizes the full superposition at the same state count. The lower bound applied to the shifted stationary void shows that the added arrivals cannot reduce the count.

For $`\Omega\leq a`$ with a nonreal pair, $`b^2\leq 3x^2/4`$ and therefore $`g/b\geq\sqrt 3`$. The cycle then uses exactly three states. For real poles the three-stage construction already applies. For $`\Omega>a`$, $`b`$ is positive for every efficiency and perfect detection gives $`g=0`$. As $`\eta\uparrow1`$ at fixed $`\Omega>a`$, $`x\sim (1-\eta)k/B`$ and $`b\to\sqrt B`$. The integer ceiling contributes a bounded error and

$$
n_{\ast}\sim \frac{2\pi(\Omega^2-a^2)^{3/2}}{3a\Omega^2}\frac{1}{1-\eta}.
$$

## Peak event rate near perfect detection

The state count and the event rate charge different resources. In a classical model the peak total rate of silent transitions and arrivals, including arrivals that leave the state unchanged, is $`M=\max_j[-(D_0)_{jj}]`$. For a damped pair the lower-bound block above has Perron value $`\kappa`$ and gap $`a_{\ast}\leq g`$. Its conservative similarity has maximum exit rate at most $`M+\kappa`$. Uniformizing it at this rate gives a stochastic matrix with eigenvalue $`1+(-a_{\ast}+ib)/(M+\kappa)`$, whose modulus is at most one. Therefore

$$
M\geq \frac{a_{\ast}^2+b^2}{2a_{\ast}}-\kappa
\geq \frac{g^2+b^2}{2g}-r_0+d.
$$

The second inequality uses $`\kappa=r_0-g-d+a_{\ast}`$ and the fact that $`b^2/(2u)-u/2`$ decreases for $`u>0`$.

The state-optimal cycle also attains the leading rate as $`g\downarrow0`$ at fixed underdamped drive and fixed dark-count rate. To check this, put $`q=g/b`$, $`\mathcal F(\phi)=\log(\cos\phi+q\sin\phi)`$, $`\xi=n\alpha-2\pi\in[0,\alpha)`$, and $`t_{\ast}=L-\alpha`$. The rate equation from multiplier closure reads $`\mathcal F(L)+(n-2)\mathcal F(\beta)=0`$. Since $`\mathcal F(\alpha)=0`$, $`\mathcal F'(\alpha)=-q`$, and $`\mathcal F''\leq-1`$, the tangent bound at $`\beta`$ and quadratic bound at $`L`$ imply $`t_{\ast}^2\leq2q\xi`$. Thus $`\beta=\alpha-(\xi+t_{\ast})/(n-2)=\alpha[1-O(1/n)]`$. The largest cycle rate is $`u(\beta)`$, and the diagonal transformation leaves the diagonal of $`D_0`$ unchanged. The realized $`M=u(\beta)-r_0+d`$ is asymptotic to $`b^2/(2g)`$, the leading lower bound.
