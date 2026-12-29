# What one fixed-duration count distribution forces

## A different measurement

Use the [stationary resonant emitter](model.md) with γ = 2a > 0, drive Ω > 0, detection probability 0 < η ≤ 1 and independent Poisson dark rate d ≥ 0. Fix **one** T > 0. Supply the entire population distribution of the number of arrivals in a stationary interval of duration T. The interval starts at a generic time. This differs from recording the [bin of each gap](full-period-bins.md) or estimating a histogram from a finite sample.

Let M be the [minimum classical state count for exact timestamps](exact-state-count.md), allowing infinity. Let m_T be the analogous minimum for this one distribution. Competitors are stationary finite autonomous Markov arrival processes, allowing silent transitions, transitions with an arrival, same-state arrivals and reducible hidden generators.

**Theorem.** For every T > 0,

    min{M, 9} ≤ m_T ≤ M.

This identifies the minimum when M ≤ 9. Above nine, the lower bound applies even at perfect detection when M can be infinite. We do not conclude infinite memory from the histogram alone. The upper bound follows by using a timestamp simulator whenever one exists.

## 1. How the count variable enters

Let z mark each click. In the coordinates ground population, excited population and imaginary part of the ground–excited coherence, the emitter's tilted generator for detected fluorescence is

    A(z) = [[0, 2a(1−η+ηz), −Ω],
            [0, −2a,          Ω],
            [Ω/2, −Ω/2,     −a]].

Indeed only the jump that repopulates the ground state gets the factor 1−η+ηz. The unused real coherence is initially zero and decoupled. With stationary column v at z = 1 and row l = (1,1,0), the probability generating function is

    G(z) = exp(dT(z−1)) l exp(T A(z)) v.

Both this expression and the classical counterpart are entire. Equality of all count probabilities implies equality as entire functions. It is legitimate to use z larger than one in the proof, with no access to a second duration.

The eigenvalue exponents λ include the dark shift. With u = λ−d(z−1)+a they obey

    u³ + (Ω²−a²)u = (1−η+ηz) aΩ².                      (1)

This polynomial is irreducible over the rational functions in z. Before the affine change of variable it is linear in z with nonzero constant coefficient of z, so any factor independent of z divides that constant. Primitivity then gives irreducibility over the field. For positive z there is one positive root u, simple since the constant on the right is positive and the left derivative there is positive. Its exponent L(z) is real analytic, L(1) = 0, and the other two roots have strictly smaller real parts. At large positive z their imaginary parts grow in magnitude as a positive constant times z^(1/3), and

    L(z) − d(z−1) ∼ (η aΩ² z)^(1/3).

The coefficient of exp(T L(z)) is l Π(z) v for the simple spectral projector Π. It equals one at z = 1. It is algebraic, hence nonzero for all sufficiently large positive z and bounded above and below in modulus by powers of z. The two subdominant terms have algebraic coefficients and an exponentially smaller magnitude there. Consequently ln G(z)/T = L(z) + O(ln z).

## 2. Separating algebraic exponents at fixed time

On a local branch, a matrix with polynomial entries has algebraic eigenvalues. At fixed T its exponential is a sum of exponentials of T times those eigenvalues with algebraic matrix coefficients. This follows from Jordan form over an algebraic splitting field, including the finite polynomial in T from each nilpotent block. Exceptional values of z can be avoided by working initially on a regular open set.

**Separation lemma.** Exponentials exp(f_j) of algebraic functions with pairwise nonconstant differences are linearly independent over algebraic functions. For a proof, take a relation with the fewest nonzero terms, divide by its first term, then differentiate. The constant term disappears. Minimality forces every remaining coefficient to satisfy da/a = −d(f_j−f₁). On the compact Riemann surface of a common finite algebraic extension, a nonconstant meromorphic function has a pole. Its differential has a pole of order at least two there, whereas a logarithmic derivative has at most simple poles. This contradiction proves the lemma. The argument applies to identities of germs because the differential identities continue on the common surface.

Thus in two equal generating functions, after grouping exponents differing by constants, the resulting algebraic coefficients agree class by class. The grouping matters. At one T, shifting an exponent by c simply multiplies its coefficient by exp(Tc).

## 3. Follow a largest classical exponent

In row convention a competitor has generating function π exp(T D(z)) 1, where D(z) = D₀+zD₁, D₀ is Metzler, D₁ is nonnegative, and π is stationary for the generator D(1). Discard transient and zero-mass classes. Each remaining closed class at z = 1 stays irreducible and closed for all z > 0 because the off-diagonal summands are nonnegative. Its Perron exponent is simple, real analytic there and zero at one. Pick a class with largest exponent P(z) for all sufficiently large positive z. Such a choice is possible because a nonzero algebraic difference has only finitely many zeros.

We have ln G(z)/T = P(z) + O(ln z). For a lower bound, normalize a positive right Perron vector in the chosen block to have largest component one. Comparing it to the ones vector bounds G from below by exp(TP) times the smallest positive stationary entry on that block. For the upper bound, unitarily triangularize D(z). Its entries are O(1+z). In the iterated integral expansion in strictly upper triangular entries, at most n−1 such factors survive in dimension n, and the diagonal exponential factors have product bounded by exp(TP) in modulus. This gives a polynomial times exp(TP).

Combining with the quantum growth estimate, P(z)−d(z−1) grows as (ηaΩ² z)^(1/3). Its minimal polynomial has degree at least three. Indeed, after clearing denominators, the powers from degrees j = 0,1,2 in that variable would have distinct leading orders modulo one, so a largest power could not cancel. The same degree bound applies to P itself by the affine change.

## 4. Two alternatives

**If P and L differ by a constant**, analytic continuation along z > 0 and P(1) = L(1) = 0 make that constant zero. The characteristic polynomial of the chosen block contains the entire quantum cubic by irreducibility. Taking z down to zero, the silent matrix on this block has spectral abscissa L(0) by continuity and has all three cubic roots, counting multiplicities. The dimension is at least three.

For the oscillatory case let the other pair be L(0)−g ± ib. An irreducible diagonal block of the silent matrix contains that pair. Its own Perron value κ is at most L(0). Subtract κ and conjugate by the diagonal positive Perron vector to obtain a generator. The pair now has real part −h with 0 ≤ h ≤ g. The [generator sector bound](exact-state-count.md#the-generator-sector-bound) gives arctan(h/b) ≥ π divided by the block size. This forces at least M states and excludes a finite realization when g = 0. For three real roots the degree bound suffices.

**Otherwise**, P is inequivalent to all three quantum exponents. The other two have unbounded imaginary parts on the positive ray. Every classical contribution at the exact exponent P comes from a top Perron mode because P has maximal real part. These coefficients are strictly positive there by positive spectral projections and stationary weights. No non-Perron mode can have the same real part in such an irreducible continuous-time block. The separation lemma therefore forces another classical eigenvalue P+c for some nonzero constant c, to cancel the grouped coefficient. Its minimal polynomial is a translation of that of P, also of degree at least three and distinct because a finite root set cannot be invariant under a nonzero translation.

The nonzero coefficient at L likewise forces a classical eigenvalue L+c′. Its translated cubic is distinct from both previous factors. If either factor coincided with that cubic, P would be a constant shift of a quantum root, contrary to this case. Thus at least three distinct irreducible factors of degree ≥ 3 divide the total classical characteristic polynomial. Its degree is at least nine, proving the theorem.

## A regular case and the limitation

If each occupied classical block has simple spectrum at z = 1, the first alternative is mandatory. All its spectral projectors are regular there. The coefficient of a non-Perron mode vanishes at z = 1 because the ones vector is then a Perron vector. In the class of P the Perron coefficients at one are positive and all equivalent Perrons have zero shift. Cancellation is impossible. Under this hypothesis any exact competitor requires at least M states. For arbitrary hidden generators subdominant projectors can become singular at collisions, so this last evaluation cannot be used without more information.

The [related-work guide](../references/RELATED_WORK.md) covers Markov realizations and waiting poles. [Inverse counting statistics](https://arxiv.org/abs/1311.2673) studies reconstruction from counting data. The argument here uses the whole generating function at a single duration and compares positive realizations through their algebraic exponent classes. The nine-state bound is a degree obstruction, not an explicit nine-state simulator.

Run `python verification/check_extension.py` with NumPy and SciPy to check the tilted cubic, a stationary mean and the five-state example. The finite calculations do not test every hidden process.
