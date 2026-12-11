# ARC-03: A Gram-positivity test — where the ARC-01/02 families sit relative to the quantum set
 
**Status:** v0.3, reproducible with [`arc_03_positivity_test.py`](arc_03_positivity_test.py) using the pinned [`requirements.txt`](requirements.txt). Run `/tmp/arc-venv/bin/python ARC/arc_03_positivity_test.py` after the setup command in ARC-01. The code prints software versions, quadrature settings, sampled coefficients, and a resolution-convergence check. The quadrature estimates have no rigorous error certificate; they are numerical evidence, not certified signs. Follows [ARC-01](ARC-01-Gibbs-consistency_correlations.md) and [ARC-02](ARC-02-L0-Weight.md).
 
## 1. Criterion (exact)
 
For unbiased bipartite correlators, Tsirelson's vector criterion says a finite matrix $E(a_i,b_j)$ is quantum-realizable iff it can be written $E(a_i,b_j)=\langle u_i,v_j\rangle$ for unit vectors. For the rotation-covariant raw correlator in these notes, $E(\theta=0)=1$: using the same direction at both wings gives $\langle u_a,v_a\rangle=1$, which forces $u_a=v_a$. Thus every finite matrix $K_{ij}=E(a_i\cdot a_j)$ must be positive semidefinite. By Schoenberg's theorem, for a continuous zonal kernel on $S^2$ this is equivalent to a Legendre expansion with nonnegative coefficients:
 
**$E(\theta)=\sum_{\ell=0}^{\infty}c_\ell P_\ell(\cos\theta)$; quantum-admissible in this correlator class iff $c_\ell\ge0$ for every $\ell$, with $\sum_\ell c_\ell=E(0)=1$.**
 
This is an exact criterion for this restricted, unbiased, rotation-covariant, perfect-same-setting correlator class. A negative exact coefficient is enough to disqualify the full kernel; finitely many nonnegative numerically estimated coefficients do not certify positivity of all coefficients. The test concerns correlators only and does not construct a quantum state or a physical spin-structured ARC realization.
 
## 2. Results
 
**ARC-01 Gibbs family** ($\rho\propto\exp[\kappa(a\cdot\lambda)(b\cdot\lambda)]$). The reproducible script uses midpoint sphere quadrature at 360×720 for its coefficient table, a 64-node Gauss–Legendre integral over $\cos\theta$, and prints a convergence comparison at 180×360, 360×720, and 720×1440. The $\kappa=0$ control should have all even coefficients zero; the finite-precision residual is reported by the script.
 
| κ | 0 | 0.02 | 0.1 | 0.5 | 1.0 | 1.6088 (κ\*) | 3.0 |
|---|---|---|---|---|---|---|---|
| c₂ | 0.0000 | −0.0021 | −0.0104 | −0.0519 | −0.1029 | −0.1622 | −0.2799 |
 
The estimated $c_2$ is negative for every displayed nonzero $\kappa$, and its sign is stable across the printed resolution comparison:

| $\kappa$ | 180×360 | 360×720 | 720×1440 |
|---:|---:|---:|---:|
| 0.02 | −0.002084 | −0.002084 | −0.002083 |
| 0.5 | −0.051927 | −0.051927 | −0.051917 |
| 1.6088 (κ\*) | −0.162244 | −0.162245 | −0.162213 |

The negative $c_2$ estimate at the tuned-CHSH value $\kappa_*=1.6088$ is strong numerical evidence against quantum admissibility at that parameter; the estimate is stable across the displayed grids. Since no rigorous quadrature error bound is computed, this script alone does not certify the exact sign and therefore does not prove exclusion. The same limitation applies to the other displayed nonzero values. This finite numerical scan is also **not** an analytic proof for every $\kappa>0$; a proof of the global statement remains open. The $\kappa=0$ point is the classical Bell correlator $E=(2/\pi)\arcsin(\cos\theta)$; its exact expansion has nonnegative odd-mode coefficients and vanishing even modes.
 
Finite-setting witnesses use RNG seed 3 and random sets of 8–20 directions (200 sets per size). The smallest sampled Gram eigenvalues are −0.350 at $\kappa=0.5$ and −1.207 at $\kappa=1.609$. These are witnesses only for the tested sets, not a full positivity proof; interpolation noise makes this check unreliable at very small $\kappa$. Use the Legendre coefficient as the primary diagnostic, with the resolution check.
 
The script also scans CHSH values for pure Legendre modes $\ell=1,\ldots,79$ in one fixed symmetric setting configuration. This is only a finite diagnostic. No all-$\ell$ extremality theorem is claimed here; maximal-CHSH rigidity is a known quantum result, not an ARC derivation.
 
## 3. What this means for ARC
 
1. **Gram positivity is a candidate structural principle:** postulate a unit-vector representation $E(a,b)=\langle u_a,u_b\rangle$. It gives quantum-admissible correlators in this restricted class. Nothing in the present ARC/L0 axioms derives this bilinear structure; it is an additional assumption. The ARC-01 scalar Gibbs weight fails the positivity test at the displayed nonzero $\kappa$ values.
2. Positivity alone does **not** pick the cosine: any mixture Σ c_l P_l with c_l ≥ 0 passes. Selection of l = 1 needs maximal CHSH violation (or a spin-½ covariance assumption).
3. The ARC-02 lune model has the exact raw correlator $E=\cos\theta$, so its kernel is $K(a,b)=a\cdot b$ (pure $\ell=1$, $c_1=1$) and is PSD for every finite direction set. Its exact angular law is built into the inverse design; it remains a fit, not a mechanism.
 
## 4. Corrections to earlier notes
 
- **ARC-01 §3/§5:** reaching $2\sqrt2$ at the tuned $\kappa_*$ in a restricted CHSH family does not establish quantum admissibility of the full correlator: the quadrature estimate of $c_2$ is negative. At $\kappa=0.5$, the restricted CHSH value is about 2.272 while the sampled $c_2<0$. The current test gives numerical evidence at sampled values, with no certified quadrature error or analytic proof for every $\kappa>0$. CHSH alone can miss a positivity failure.
- **ARC-02 §5.2:** "any f(θ) is no-signalling-consistent" remains true. Gram positivity now supplies a restriction (c_l ≥ 0) but not uniqueness.
 
## 5. Open criticisms (please attack)
 
- Zero-marginal correlator level only; Tsirelson's theorem is used as a black box. Physical covariant spin-structured realisations for l ≠ 1 are not analysed.
- Information causality is still **not** computed. A one-copy guessing-game check was estimated by hand and is much weaker than Tsirelson (excludes only S ≳ 3.1), so it was not run.
- Positivity "explains" the quantum set only by assuming the Gram structure; nothing in the L0 consistency axiom yet derives bilinearity.
- Finite quadrature can misestimate coefficients near zero. The script reports a resolution check; numerical evidence is limited to the tabulated parameter values and should not be promoted to a theorem over a continuum of $\kappa$.
 
## 6. Next (ARC-04 candidates)
 
1. Build an L0 admissibility rule that is a Gram structure by construction (link vectors u_a ∈ ℝⁿ, E = ⟨u_a, u_b⟩) and ask whether it is natural enough to be an axiom rather than a restatement of Tsirelson.
2. Implement the many-copy information-causality test and see which f(θ) it excludes beyond positivity.
3. Three-wing extension: monogamy trade-off (diamond vs circle) for the positive cone.
 
## 7. References
 
- B. S. Tsirelson, "Quantum analogues of the Bell inequalities. The case of two spatially separated domains", J. Soviet Math. 36, 557 (1987); I. J. Schoenberg, Duke Math. J. 9, 96 (1942). Schoenberg's zonal positive-definiteness criterion is also summarized in [these lecture notes](https://drna.padovauniversitypress.it/system/files/papers/Wright-2013-Lecture01.pdf).
 
