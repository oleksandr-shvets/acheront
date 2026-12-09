# ARC-03: A Gram-positivity test — where the ARC-01/02 families sit relative to the quantum set
 
**Status:** v0.1, reproducible with [`arc_03_positivity_test.py`](arc_03_positivity_test.py) (numpy + scipy, about 1 minute). Follows [ARC-01](ARC-01-Gibbs-consistency_correlations.md) and [ARC-02](ARC-02-L0-Weight.md). It **corrects an interpretation in ARC-01** (see §4).
 
## 1. Criterion (exact)
 
For correlators with unbiased marginals (all our models), Tsirelson's theorem (1987) says E(a,b) is quantum-realisable iff E(a_i, b_j) = ⟨u_i, v_j⟩ for unit vectors. For a rotation-covariant correlator E(a·b) with E(0) = 1 this forces v_a = u_a, so the kernel K(a,b) = E(a·b) must be positive semidefinite on S². By Schoenberg's theorem that holds iff all Legendre coefficients are non-negative:
 
**E(cos θ) = Σ c_l P_l(cos θ), quantum-realisable ⟺ c_l ≥ 0 for all l.**
 
This is a test at the level of correlators (any dimension, any dichotomic observables), stronger than any single CHSH inequality because it constrains all finite setting sets at once. It says nothing about spin-structured (covariant) realisations.
 
## 2. Results
 
**ARC-01 Gibbs family** (ρ ∝ exp(κ(a·λ)(b·λ))). Quadrature 360×720; the κ = 0 control gives c_even = 0 to < 10⁻⁴.
 
| κ | 0 | 0.02 | 0.1 | 0.5 | 1.0 | 1.609 (κ\*) | 3.0 |
|---|---|---|---|---|---|---|---|
| c₂ | 0.0000 | −0.0021 | −0.0104 | −0.0519 | −0.1029 | −0.1623 | −0.2799 |
 
c₂ ≈ −0.10 κ at small κ: the family **leaves the quantum set immediately for any κ > 0**. The classical point κ = 0 (E = (2/π) arcsin cos θ, c₁ = 3/4) sits exactly on the boundary c_even = 0.
 
Finite-setting witnesses (random sets of 8–20 directions, Gram matrix of E): most negative eigenvalue −0.35 at κ = 0.5 and −1.21 at κ\*. (At very small κ interpolation noise is comparable to the effect, so for tiny κ rely on c₂, not on the witness.)
 
**CHSH extremality inside the quantum cone.** For pure Legendre modes, S = 3E(45°) − E(135°) equals 2.8284 for l = 1 (E = cos θ), 1.142 for l = 9, and lower for others (l ≤ 79 scanned). A mixture with c_l ≥ 0 can reach 2√2 only if it is pure l = 1. So **given Gram positivity, saturating Tsirelson selects exactly the cosine law.** This is the known rigidity of maximal CHSH violation, not a new result.
 
## 3. What this means for ARC
 
1. **Gram positivity is a candidate structural principle:** "relational consistency is an inner product: correlation between two events = overlap of their link vectors, E(a,b) = ⟨u_a, u_b⟩." It carves out exactly the quantum correlator set. The ARC-01 scalar Gibbs weight is not of this form.
2. Positivity alone does **not** pick the cosine: any mixture Σ c_l P_l with c_l ≥ 0 passes. Selection of l = 1 needs maximal CHSH violation (or a spin-½ covariance assumption).
3. The ARC-02 lune model with f = cos²(θ/2) passes trivially, since it is pure l = 1 by construction. It remains a fit, not a mechanism.
 
## 4. Corrections to earlier notes
 
- **ARC-01 §3/§5:** the statement that the family "interpolates classical → Tsirelson → PR with the quantum point interior" is misleading. S\*(κ) = 2√2 at κ\* ≈ 1.609, but the correlations at that κ are **not** quantum (c₂ < 0). In fact they are non-quantum for every κ > 0, with CHSH still at 2.27 for κ = 0.5. CHSH alone hides the superquantum character of the family.
- **ARC-02 §5.2:** "any f(θ) is no-signalling-consistent" remains true. Gram positivity now supplies a restriction (c_l ≥ 0) but not uniqueness.
 
## 5. Open criticisms (please attack)
 
- Zero-marginal correlator level only; Tsirelson's theorem is used as a black box. Physical covariant spin-structured realisations for l ≠ 1 are not analysed.
- Information causality is still **not** computed. A one-copy guessing-game check was estimated by hand and is much weaker than Tsirelson (excludes only S ≳ 3.1), so it was not run.
- Positivity "explains" the quantum set only by assuming the Gram structure; nothing in the L0 consistency axiom yet derives bilinearity.
- Quadrature error in c_l is about 10⁻⁴; the conclusion for κ ≥ 0.02 does not depend on it.
 
## 6. Next (ARC-04 candidates)
 
1. Build an L0 admissibility rule that is a Gram structure by construction (link vectors u_a ∈ ℝⁿ, E = ⟨u_a, u_b⟩) and ask whether it is natural enough to be an axiom rather than a restatement of Tsirelson.
2. Implement the many-copy information-causality test and see which f(θ) it excludes beyond positivity.
3. Three-wing extension: monogamy trade-off (diamond vs circle) for the positive cone.
 
## 7. References
 
- B. S. Tsirelson, "Quantum analogues of the Bell inequalities. The case of two spatially separated domains", J. Soviet Math. 36, 557 (1987); I. J. Schoenberg, Duke Math. J. 9, 96 (1942) — **cited from memory, not re-checked here**.
 
