# ARC-02: What the L0 weight must look like (inverse design, spinor test)
 
**Status:** v0.1, computed and reproducible with [`arc_02_lune_inverse_model.py`](arc_02_lune_inverse_model.py) (numpy + scipy). Follows [ARC-01](ARC-01-Gibbs-consistency_correlations.md). The result is largely **negative / clarifying**: it relocates the open problem, it does not solve it.
 
## 1. Question
 
ARC-01 showed a one-parameter scalar Gibbs weight on an S² link gives exact no-signalling and tunable CHSH, but not the −cos θ law. ARC-02 asks: (a) what weight *would* give the exact law within the same deterministic sign model, and (b) does a spinor (S³) link variable supply the missing structure?
 
## 2. Inverse design (exact)
 
Setup: link λ ∈ S², outcomes A = sign(a·λ), B = −sign(b·λ), no-signalling marginals P(A=+) = P(B=+) = ½. Write E = ⟨sign(a·λ) sign(b·λ)⟩ (singlet-convention correlation is −E).
 
- The two marginal constraints force the opposite-sign lunes to carry equal mass, and E = cos θ is equivalent to **P(same sign) = cos²(θ/2)**.
- The minimal-TV solution keeps λ uniform inside each of the four lunes cut by the planes ⊥ a and ⊥ b and only reweights the lune masses. In Gibbs form ρ ∝ exp(μ·sign(x)), x = (a·λ)(b·λ), this needs a coupling
 
  **μ(θ) = ½ ln[ cot²(θ/2) · θ/(π − θ) ]**
 
  which is not constant: μ(10°) = 1.02, μ(30°) = 0.51, μ(60°) = 0.20, μ(90°) = 0, and odd under θ → π − θ.
 
Verified numerically: E = cos θ at all tested angles, P(A=+) = ½ exactly, CHSH = 2.8284 (= 2√2).
 
**Measurement-dependence cost.** Max TV between ρ and uniform is 0.105 (θ ≈ 39.5°). Hall's measure (largest TV between conditionals over setting pairs, search over 8 angles, 25 restarts) gives M/2 ≥ 0.1417, so F ≲ 0.858. This matches Hall's published ≈14% relaxation (PRL 105, 250404 (2010)), consistent with this being essentially his cost. Caveat: the search gives a lower bound on M/2; F is therefore an upper bound.
 
**Why ARC-01 failed:** a constant κ and a magnitude-dependent scalar weight cannot supply a θ-dependent, sign-only, antisymmetric μ(θ).
 
## 3. Where the half-angle lives
 
P(same) = cos²(θ/2) is the spin-½ overlap |⟨ξ_a|ξ_b⟩|². Verified numerically: the minimal distance between the Hopf fibres of a and b on S³ is θ/2, and cos² of that distance equals |⟨ξ_a|ξ_b⟩|² (e.g. θ = 70°: 0.671 both). An S² link carries only integer-angle geometry (lune area ∝ θ/π); the double cover that produces θ/2 lives on S³. So the structure ARC-01 lacked is plausibly the SU(2) double cover.
 
**But this is not a derivation.** Stating "P(same) = cos² of the S³ fibre distance" restates the Born rule geometrically, with a free choice of function. Nothing in the consistency axiom selects it.
 
## 4. Naive spinor weight fails no-signalling
 
A gauge-invariant weight from the Bargmann invariant, Re Tr[Π_a Π_b Π_n] = (1 + a·b + (a+b)·n)/4, is odd in n and gives P(A=+ | a, b) ≠ ½: e.g. κ = 4, b at 30° → 0.864; at 90° → 0.724. So a naive spinor Gibbs weight **signals**. Any spinor rule needs an even (n → −n symmetric) construction.
 
## 5. Conclusions
 
1. The exact quantum law, no-signalling and Tsirelson saturation are all reproducible by an explicit setting-dependent weight at Hall's known cost (F ≈ 0.86). The existence of such a model is not new.
2. In this model class **any** f(θ) = P(same) is no-signalling-consistent; PR correlations are reachable too. No ceiling at 2√2 arises. The ceiling is therefore not explained by a richer link variable; **a selection principle for cos²(θ/2) is what is missing**.
3. Spinor/double-cover geometry is the natural *home* of the half-angle, but its use here is circular unless an independent principle selects it.
 
## 6. Open criticisms (please attack)
 
- The lune model is hand-built from the target; it demonstrates the cost of the law, not a mechanism.
- Hall's M is assumed TV-type; verify against the paper's exact definition.
- "Spinor link" was tested only in the naive gauge-invariant form. Even-symmetrized or phase-dependent outcome rules are untested.
- Information causality for general f(θ) is not computed. Candidate selection principles (information causality, macroscopic locality, local orthogonality, Tsirelson/Schoenberg-type positivity of the correlation kernel) are untested here.
- Multipartite behaviour, Born rule beyond two outcomes, and all gravity/URG content remain untouched.
 
## 7. Next (ARC-03 candidates)
 
1. Which f(θ) survive information causality / macroscopic locality in this model class? Does cos²(θ/2) come out as the boundary?
2. Even-symmetrized spinor weights: does any gauge-invariant, no-signalling weight produce f(θ) without being fitted?
3. Three-wing extension of the lune model and the diamond-vs-circle monogamy test.
 
