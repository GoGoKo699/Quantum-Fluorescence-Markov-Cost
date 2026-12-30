# A random duration restores the full memory cost

Use the stationary emitter and classical competitors of the [fixed-duration problem](extension.md). Choose μ and Δ strictly positive and known. Independently draw K from a Poisson distribution of mean μ. Begin in stationarity, observe for KΔ and supply only the **law of the count**, including zero. The same external randomization applies to both models. A competitor cannot observe K or choose its own initial distribution for each duration. Only the simulator states count.

The minimum equals [the timestamp minimum M](exact-state-count.md) for every such clock, with the same dark counts, drive and efficiency. In particular at perfect efficiency above threshold no finite classical simulator suffices. This ideal distinction can be very poorly conditioned in finite data.

## What the clock amplifies

With the dark shift included in the tilted matrix A(z) and the trace and initial vectors as [defined previously](extension.md), conditioning gives the entire probability generating function

```math
G(z)=\ell\exp\{\mu(\exp(\Delta A(z))-I)\}v.
```

The series converges locally uniformly by the matrix norm bound. The classical row convention gives the same expression with its tilted generator, stationary row and ones column. Thus equality of the histogram gives equality also for large positive real z.

The quantum cubic has a unique dominant real root L after shifting. For large z all three roots are simple and the gap in real part grows as a positive constant times the cube root of z. Its spectral coefficient is algebraic and nonzero as a function since at z = 1 the dominant mode has coefficient one. It has at most power growth and power decay on the final ray, by Puiseux expansion. The other two modes have real parts of their exponentials at most their moduli, negligible compared with exp(ΔL). The dominant coefficient must therefore be positive there. Taking logs gives

```math
\log G(z)=\mu(\exp(\Delta L(z))-1)+O(\log z).
```

## The classical side without diagonalizability

Discard unoccupied classes as in the fixed-time proof. Each remaining closed irreducible block has a simple Perron eigenvalue Pᵢ and positive right vector uᵢ for every z positive. Off-diagonal support is fixed. Normalize the vector by its largest entry. Ratios of its components are algebraic by cofactors, so its smallest component is at least an inverse power for large z. There are finitely many branches, hence the largest Pᵢ is a fixed branch P on the final ray.

For each block, the matrix obtained by averaging the time evolution is nonnegative and sends uᵢ to exp(μ(exp(ΔPᵢ)−1)) times itself. Sandwich the ones vector between uᵢ and uᵢ divided by its minimum. Multiplying by the stationary weights, the largest block contributes at least a positive constant times its exponential, and the sum at most a polynomial times that exponential. This proves the same log estimate with P replacing L.

## Recovering the silent spectrum

Subtract the estimates. The two exponentials differ by O(log z). Since L grows at least as a positive constant times the cube root of z, taking a log of their ratio makes P−L smaller than every inverse power. An algebraic germ with this property vanishes. The classical characteristic polynomial on that block thus contains the entire irreducible tilted cubic. Simplicity of the two dominant branches continues their equality down the positive ray, and continuity gives equal spectral abscissae at zero.

This is precisely the [first alternative in the fixed-time proof](extension.md). The cubic requires at least three states. At zero, the oscillating pair in a silent diagonal block lies a distance h ≤ g in real part from that block's own Perron value. The generator sector bound forces at least π/arctan(g/b) states there, with no finite solution at g = 0. The scalar dark shift leaves those gaps unchanged. Conversely a timestamp simulator produces the count by forgetting all arrival times and the independent clock. A single deterministic duration lacks this exponential amplification and the argument does not settle its general minimum.

[Project overview](../README.md) · [Reproduction](../verification/check_random-clock.py)
