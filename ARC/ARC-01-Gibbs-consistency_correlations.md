# ARC toy model: Gibbs-consistency correlations (Research Note ARC-01)
 
**Status:** exploratory toy model, v0.2 (corrected after critical review). **Not** a derivation of quantum mechanics and **not** a QM–GR bridge. It tests one narrow question: what does a single global, setting-symmetric "consistency" rule at an atemporal level (L0) buy us for bipartite Bell correlations?
 
Reproduce everything with [`ARC-01-Gibbs-chsh.py`](ARC-01-Gibbs-chsh.py) (numpy only, about 1 minute).
 
> **For reviewers / LLMs:** please read the criticisms in §6 first. Challenge every claim.
 
---
 
## 1. Question
 
ARC proposes that entanglement is non-spatiotemporal relational connectivity of an atemporal substrate (UARS). Bell's theorem constrains *correlations*, not geometry, so "local in the substrate" is not a resolution by itself. Any model reproducing CHSH > 2 must give up Bell factorization, **measurement independence**, or single outcomes. The achronous reading points to dropping time-ordered causation: correlations as constraints on whole admissible configurations (cf. Wharton, Argaman, Price). This note instantiates the simplest such constraint and measures what it does.
 
## 2. Model
 
- Configuration C = (a, b, λ, A, B). Settings a, b ∈ S² coexist (no time order). λ ∈ S² is the link direction.
- Outcomes: A = sign(a·λ), B = −sign(b·λ).
- Single admissibility axiom:
 
  **ρ(λ | a, b) ∝ exp( κ (a·λ)(b·λ) )**
 
  κ is a "consistency rigidity". κ = 0 is the classical Bell model.
- E(θ; κ) = ⟨sign(a·λ) sign(b·λ)⟩; singlet-convention model correlation = −E. Quantum target: −cos θ.
 
**Bell-assumption bookkeeping (important):** given λ, outcomes are deterministic local functions, so factorization holds. The model violates **measurement independence**: ρ depends on both settings. It is a measurement-dependent hidden-variable model, not a new loophole.
 
## 3. Results
 
**Theorem 1 (exact, all κ): no-signalling.** λ → −λ leaves (a·λ)(b·λ) invariant and swaps the hemispheres {a·λ > 0} and {a·λ < 0}, so P(A=+ | a, b) = ½ for every b (same for B). Verified numerically. *Caveat:* this is a consequence of the weight being even in λ, not a structural principle.
 
**Exact facts:** E(θ; 0) = 1 − 2θ/π (classical, S = 2). E(π; κ) = −1 for all κ (x = −(a·λ)² ≤ 0). The CHSH optimum sits at α = 60° (settings 0°, 60°, 120°, −60°), a cusp caused by that, so S\*(κ) = 1 + 3E(60°; κ). A brute-force search over planar settings gives the same value (e.g. 2.8284 at κ\*). A 3D search found nothing larger once evaluated exactly.
 
| κ | 0 | 0.5 | 1 | **1.609** | 2 | 3 | 5 | 10 | → ∞ |
|---|---|---|---|---|---|---|---|---|---|
| S\*(κ) | 2.00 | 2.272 | 2.534 | **2.828** | 3.000 | 3.366 | 3.788 | 3.992 | 4 |
 
So the family interpolates classical → Tsirelson → PR-box bound. **κ\* ≈ 1.609 gives S = 2√2 by tuning, not derivation.** Quadrature error ≈ 0.002–0.005.
 
**Angular law at κ\*: not reproduced.**
 
| θ | 15° | 30° | 45° | 60° | 75° | 90° | 105° | 120° | 135° | 150° | 165° |
|---|---|---|---|---|---|---|---|---|---|---|---|
| model | −0.913 | −0.822 | −0.722 | −0.609 | −0.480 | −0.329 | −0.156 | +0.040 | +0.259 | +0.494 | +0.744 |
| −cos θ | −0.966 | −0.866 | −0.707 | −0.500 | −0.259 | 0 | +0.259 | +0.500 | +0.707 | +0.866 | +0.966 |
| dev | +0.053 | +0.044 | −0.015 | −0.109 | −0.221 | −0.329 | −0.415 | −0.460 | −0.449 | −0.372 | −0.222 |
 
RMS deviation ≈ 0.29, maximum ≈ 0.46 at 120°. Agreement only near 45° (partly by construction).
 
**Measurement dependence at κ\*.** Total-variation distance between ρ(λ|a,b) and the uniform distribution is 0.17–0.21 (relative entropy 0.08–0.12 nats). Using Hall's measure (F = 1 − M/2, TV-type), the largest TV between conditionals over the four optimal CHSH setting pairs is **0.329, so F ≈ 0.67**. For comparison, Hall (PRL 105, 250404 (2010)) reproduces *all* singlet correlations with F ≈ 0.86 (14% relaxation) and reaches the maximal CHSH value 4 with F = 2/3. So this model is **no more economical** than known models. *Caveat:* I assume the TV form of Hall's M; check against the paper's exact definition.
 
## 4. Corrections to earlier drafts
 
1. An early analytic "proof" that E(90°; κ) = 0 for all κ was **wrong** (true value ≈ 0.40 at κ = 2): the sign flip of s is compensated by the sign flip in the exponent. Symmetry arguments here must be numerically checked.
2. Earlier text said the monogamy of correlations is "tied to Tsirelson", so a non-shareable link would bound S at 2√2. This was too strong. Corrected statement (Toner–Verstraete 2006; Masanes–Acín–Gisin 2006): **no-signalling theories already obey monogamy**, with the weaker "diamond" trade-off |⟨B_AB⟩| + |⟨B_AC⟩| ≤ 4; quantum theory obeys the stronger "circle" trade-off ⟨B_AB⟩² + ⟨B_AC⟩² ≤ 8, which implies Tsirelson. PR boxes are monogamous. Non-shareable links alone therefore give at most no-signalling-level monogamy and will not bound S at 2√2. An extra principle is needed (candidates in the literature: information causality, macroscopic locality, local orthogonality; Adlam derives the quantum monogamy bound from no-signalling plus information causality).
3. Earlier title claimed a QM–GR bridge. The model has **no geometric or gravitational content**; the L0/L1/L2 split is not instantiated beyond the symmetry theorem.
 
## 5. What this does and does not show
 
Shows: a one-parameter, rotation-covariant global weight gives exact no-signalling and tunable Bell violation, spanning classical to PR. The "quantum point is interior" is generic for any family that can concentrate λ, so it carries **no structural information**.
 
Does not show: derivation of 2√2, the −cos θ law, Hilbert-space structure, Born rule, multipartite behaviour, retrocausal consistency, or anything about gravity.
 
## 6. Open criticisms (please attack these)
 
- Is a setting-dependent ρ(λ|a,b) really "global admissibility" or just a conspiracy by another name? A Hall-style comparison says it is costlier than known models.
- No faithfulness / causal-inference analysis of the retrocausal reading is done.
- Exact singlet reproduction by measurement-dependent models is already known (Brans; Hall). Novelty is low.
- The scalar weight is too poor for a cosine law. Untested: spinor, bivector or quaternionic link variables.
- Does the family violate information causality for κ > κ\*? (Expected, **not computed**.)
- The three-wing weight is undefined; "extension to monogamy tests" is underdetermined.
- Entanglement → geometry (Ryu–Takayanagi-like link counts, URG metric, PPN γ) is entirely untouched.
 
## 7. Next steps (revised)
 
1. Test information causality / NPA-type bounds on the family.
2. Replace the scalar λ with a spinor-type link variable; ask whether 2√2 becomes a ceiling without tuning.
3. Define a three-wing weight explicitly, then test monogamy trade-offs (diamond vs circle).
4. Quantify measurement dependence fully (Hall's M and F over all settings).
5. Only then attempt the geometry link (link count across a cut ↔ relational distance; tensor-network toy).
 
## 8. References (checked against sources unless marked)
 
- M. J. W. Hall, PRL 105, 250404 (2010), arXiv:1007.5518.
- B. Toner & F. Verstraete, "Monogamy of Bell correlations and Tsirelson's bound", arXiv:quant-ph/0611001.
- Ll. Masanes, A. Acín, N. Gisin, "General properties of nonsignaling theories", arXiv:quant-ph/0508016.
- E. Adlam, "Tsirelson's bound and the quantum monogamy bound from global determinism", arXiv:2011.08284.
- Brans (1988), Toner & Bacon (2003), Pawłowski et al. (information causality, Nature 2009): cited from memory, not re-checked here.
 
