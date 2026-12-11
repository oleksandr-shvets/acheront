# ARC toy model: Gibbs-consistency correlations (Research Note ARC-01)

**Status:** exploratory toy model, v0.3. **Not** a derivation of quantum mechanics and **not** a QM–GR bridge. It tests one narrow question: what does a single global, setting-symmetric "consistency" rule at an atemporal level (L0) buy us for bipartite Bell correlations?

Reproduce the numerical checks with [`arc_01_gibbs_chsh.py`](arc_01_gibbs_chsh.py). From the repository root, create an environment and install the pinned dependencies once:

```sh
python3 -m venv /tmp/arc-venv
/tmp/arc-venv/bin/python -m pip install -r ARC/requirements.txt
/tmp/arc-venv/bin/python ARC/arc_01_gibbs_chsh.py
```

The script prints dependency versions, quadrature resolution, the tuned parameter, a full $0^\circ$–$180^\circ$ correlation scan (1-degree spacing), sampled no-signalling marginals, and the measurement-dependence estimates. The quadrature is deterministic midpoint integration, not random Monte Carlo; the displayed resolution and scan scope are part of the result.
 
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
 
**Bell-assumption bookkeeping and cost:** given λ, outcomes are deterministic local functions, so outcome factorization holds. However, the model explicitly drops **measurement independence**: the conditional prior $\rho(\lambda|a,b)$ depends on both freely selected settings. It is therefore a measurement-dependent hidden-variable model, not a local-hidden-variable model satisfying Bell's full assumptions.

Use Hall's measure
$$M=\sup_{a,b,a',b'}\int |\rho(\lambda|a,b)-\rho(\lambda|a',b')|\,d\lambda,\qquad F=1-M/2.$$
Equivalently, if $\mathrm{TV}(p,q)=\tfrac12\int|p-q|$, then $M/2=\sup\mathrm{TV}$ and $F=1-\sup\mathrm{TV}$. This is the model's measurement-independence cost. It is distinct from $\mathrm{TV}(\rho(\cdot|a,b),\rho_{\rm uniform})$ and from relative entropy to a fixed prior. A maximum over only the four displayed CHSH setting pairs is a **lower bound** on Hall's all-settings supremum, hence gives only an **upper bound** on global $F$.
 
## 3. Results
 
**Theorem 1 (exact, all κ): no-signalling.** $\lambda\mapsto-\lambda$ leaves $(a\cdot\lambda)(b\cdot\lambda)$ invariant and swaps the two outcome hemispheres, so $P(A=+|a,b)=P(B=+|a,b)=1/2$ for every pair of settings. This follows analytically from the even weight; the script checks the marginals numerically on the stated finite setting grid. It is not an independent structural principle.
 
**Analytic checks:** $E(\theta;0)=1-2\theta/\pi$ and $E(\pi;\kappa)=-1$. In the symmetric coplanar CHSH family used by the script, $S(\alpha,\kappa)=3E(\alpha;\kappa)-E(3\alpha;\kappa)$; the script scans $\alpha=30^\circ,31^\circ,\ldots,90^\circ$. Its maximum is reported as a grid maximum in this restricted family, not a proof of the unrestricted four-setting optimum.
 
| κ | 0 | 0.5 | 1 | **κ\*** | 2 | 3 | 5 | 10 | → ∞ |
|---|---|---|---|---|---|---|---|---|---|
| $S_{\rm sym,grid}$ | 2.00 | 2.272 | 2.534 | **2.828** | 3.000 | 3.366 | 3.788 | 3.992 | 4 |
 
So this one-parameter family reaches the Tsirelson value within the specified symmetric CHSH configuration and tends toward the algebraic PR bound as $\kappa\to\infty$. **$\kappa_*$ is tuned to the target, not derived.** The script reports the tuned value and a full angular-law residual scan; no numerical value should be read as an unrestricted CHSH optimization.
With the pinned quadrature and 25 bisection iterations, it reports $\kappa_*=1.6088$ for $S_{\rm sym}(60^\circ)=2\sqrt2$.
 
**Full angular law at κ\*: not reproduced.** The script compares $E(\theta;\kappa_*)$ with $\cos\theta$ at every integer degree from $0^\circ$ through $180^\circ$ and prints max and RMS residuals; this is a dense numerical scan, not an analytic all-angle identity.
 
| θ | 15° | 30° | 45° | 60° | 75° | 90° | 105° | 120° | 135° | 150° | 165° |
|---|---|---|---|---|---|---|---|---|---|---|---|
| singlet model $-E$ | −0.913 | −0.822 | −0.722 | −0.609 | −0.480 | −0.329 | −0.156 | +0.040 | +0.259 | +0.494 | +0.744 |
| target $-\cos\theta$ | −0.966 | −0.866 | −0.707 | −0.500 | −0.259 | 0 | +0.259 | +0.500 | +0.707 | +0.866 | +0.966 |
| deviation | +0.053 | +0.044 | −0.015 | −0.109 | −0.221 | −0.329 | −0.415 | −0.460 | −0.449 | −0.372 | −0.222 |
 
At this displayed table's 15-degree points RMS deviation is approximately 0.290; the script's full 1-degree scan gives RMS $0.280106$ and maximum absolute deviation $0.463069$ at $125^\circ$. Agreement near $45^\circ$ is partly by construction through tuning the symmetric CHSH value.
 
**Measurement-dependence cost at κ\*.** On the four displayed CHSH setting pairs, the script estimates $\max\mathrm{TV}(\rho_{ab},\rho_0)=0.192379$, $\min\mathrm{TV}(\rho_{ab},\rho_0)=0.180058$, and maximum pairwise $\mathrm{TV}(\rho_{ab},\rho_{a'b'})\approx0.328624$. Only the last is Hall's pairwise cost, sampled over this finite set. The reported values use numerical quadrature without a certified error bound, so they are finite numerical estimates, not rigorous bounds. The Gibbs model's all-settings $M$ and $F$ remain uncomputed. Hall's definition and comparison values are in [Hall 2010](https://arxiv.org/abs/1007.5518).
 
## 4. Corrections to earlier drafts
 
1. An early analytic "proof" that E(90°; κ) = 0 for all κ was **wrong** (true value ≈ 0.40 at κ = 2): the sign flip of s is compensated by the sign flip in the exponent. Symmetry arguments here must be numerically checked.
2. Earlier text said the monogamy of correlations is "tied to Tsirelson", so a non-shareable link would bound S at 2√2. This was too strong. Corrected statement (Toner–Verstraete 2006; Masanes–Acín–Gisin 2006): **no-signalling theories already obey monogamy**, with the weaker "diamond" trade-off |⟨B_AB⟩| + |⟨B_AC⟩| ≤ 4; quantum theory obeys the stronger "circle" trade-off ⟨B_AB⟩² + ⟨B_AC⟩² ≤ 8, which implies Tsirelson. PR boxes are monogamous. Non-shareable links alone therefore give at most no-signalling-level monogamy and will not bound S at 2√2. An extra principle is needed (candidates in the literature: information causality, macroscopic locality, local orthogonality; Adlam derives the quantum monogamy bound from no-signalling plus information causality).
3. Earlier title claimed a QM–GR bridge. The model has **no geometric or gravitational content**; the L0/L1/L2 split is not instantiated beyond the symmetry theorem.
 
## 5. What this does and does not show
 
Shows: a one-parameter, rotation-covariant setting-dependent weight gives exact no-signalling and tunable Bell violation. The script samples one symmetric CHSH family and scans the full correlation angle at its tuned $\kappa$; it does not establish an unrestricted CHSH maximum or a quantum-mechanical model. ARC-03 separately tests quantum admissibility.
 
Does not show: derivation of 2√2, the −cos θ law, Hilbert-space structure, Born rule, multipartite behaviour, retrocausal consistency, or anything about gravity.
 
## 6. Open criticisms (please attack these)
 
- The all-settings Hall measurement-dependence cost $M$ has not been computed; the four-setting comparison is only a lower bound on $M/2$.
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
 
