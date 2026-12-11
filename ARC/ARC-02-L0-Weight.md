# ARC-02: What the L0 weight must look like (inverse design, spinor test)
 
**Status:** v0.2, reproducible with [`arc_02_lune_inverse_model.py`](arc_02_lune_inverse_model.py) and the pinned dependencies in [`requirements.txt`](requirements.txt). Run `/tmp/arc-venv/bin/python ARC/arc_02_lune_inverse_model.py` after the setup in ARC-01. The script prints dependency versions, a 1-degree full-angle and no-signalling sweep, total-variation diagnostics, and the seeded finite-dimensional optimization. Follows [ARC-01](ARC-01-Gibbs-consistency_correlations.md). This is an inverse-designed toy model, not a mechanism.
 
## 1. Question
 
ARC-01 showed a one-parameter scalar Gibbs weight on an S² link gives exact no-signalling and tunable CHSH, but not the −cos θ law. ARC-02 asks: (a) what weight *would* give the exact law within the same deterministic sign model, and (b) does a spinor (S³) link variable supply the missing structure?
 
## 2. Inverse design (exact)
 
Setup: link λ ∈ S², outcomes A = sign(a·λ), B = −sign(b·λ), no-signalling marginals P(A=+) = P(B=+) = ½. Write E = ⟨sign(a·λ) sign(b·λ)⟩ (singlet-convention correlation is −E).
 
- The construction imposes equal probability on the two lunes in each sign class, which gives unbiased marginals. The target raw correlator $E=\cos\theta$ is equivalent to **$q_{\rm same}=P(\operatorname{sign}(a\cdot\lambda)=\operatorname{sign}(b\cdot\lambda))=\cos^2(\theta/2)$**.
- Under the uniform prior, the same-sign region has area fraction $p_u=1-\theta/\pi$. The density relative to that prior is constant on each sign class and reweights the total same-sign mass from $p_u$ to $q_{\rm same}$:
  $$\rho(\lambda|a,b)=\begin{cases}\frac{q_{\rm same}}{p_u}\rho_0(\lambda),&\operatorname{sign}(a\cdot\lambda)=\operatorname{sign}(b\cdot\lambda),\\[3pt]\frac{1-q_{\rm same}}{1-p_u}\rho_0(\lambda),&\operatorname{sign}(a\cdot\lambda)\ne\operatorname{sign}(b\cdot\lambda).\end{cases}$$
  Here $\rho_0$ is uniform on $S^2$. This is the minimum-$\mathrm{TV}(\rho,\rho_0)$ reweighting **within the chosen four-lune, class-uniform ansatz**; it does not establish a global minimum over all possible hidden-variable models.
- In the equivalent sign-only Gibbs notation $\rho\propto\exp[\mu(\theta)\operatorname{sign}(x)]$, $x=(a\cdot\lambda)(b\cdot\lambda)$, the required coupling is
 
  **μ(θ) = ½ ln[ cot²(θ/2) · θ/(π − θ) ]**
 
  which is not constant: μ(10°) = 1.02, μ(30°) = 0.51, μ(60°) = 0.20, μ(90°) = 0, and odd under θ → π − θ.
 
The analytic construction gives $E=2q_{\rm same}-1=\cos\theta$ for every $\theta\in[0,\pi]$, with unbiased marginals and the singlet-convention correlation $C=-E=-\cos\theta$. The uniform weighting inside each sign lune also gives no-signalling for either wing. The script checks these identities numerically at every integer angle from $0^\circ$ to $180^\circ$; the analytic argument, rather than that finite scan, establishes the all-angle law. The correlator is quantum-admissible: $K(a,b)=a\cdot b$ is a Gram kernel (Legendre coefficient $c_1=1$, all others zero), and the unbiased marginals plus $C=-\cos\theta$ recover the two-qubit singlet probabilities.
 
**Price of setting dependence.** Bell's measurement-independence premise is dropped because $\rho(\lambda|a,b)$ is explicitly conditioned on both settings. At the script's 1-degree sweep, the deviation from a fixed uniform prior has $\max_\theta\mathrm{TV}(\rho_\theta,\rho_0)=0.105224$, at $141^\circ$ (with the symmetric value near $39^\circ$). This single-prior distance is not Hall's pairwise cost.

Hall defines $M=\sup_{a,b,a',b'}\int|\rho_{ab}-\rho_{a'b'}|\,d\lambda$ and $F=1-M/2$, so $M/2$ is the supremum of pairwise total variation. The finite $160\times320$ sphere quadrature and 25 fixed-seed Nelder–Mead restarts search over four 3D setting directions give the sampled estimate $M/2\approx0.141744$ and corresponding $F\approx0.858256$. The quadrature and finite optimization are not certified, so these are finite numerical results, not rigorous bounds or the all-settings value. Hall's exact all-setting singlet result is $F=(4-\sqrt2)/3\approx0.861929$ under the same measure ([Hall 2010](https://arxiv.org/abs/1007.5518)); the current estimate suggests this inverse model may be slightly costlier, but a convergence/error analysis and global optimization are needed before claiming a precise comparison.
 
**Why ARC-01 failed:** a constant κ and a magnitude-dependent scalar weight cannot supply a θ-dependent, sign-only, antisymmetric μ(θ).
 
## 3. Where the half-angle lives
 
P(same) = cos²(θ/2) is the spin-½ overlap |⟨ξ_a|ξ_b⟩|². Verified numerically: the minimal distance between the Hopf fibres of a and b on S³ is θ/2, and cos² of that distance equals |⟨ξ_a|ξ_b⟩|² (e.g. θ = 70°: 0.671 both). An S² link carries only integer-angle geometry (lune area ∝ θ/π); the double cover that produces θ/2 lives on S³. So the structure ARC-01 lacked is plausibly the SU(2) double cover.
 
**But this is not a derivation.** Stating "P(same) = cos² of the S³ fibre distance" restates the Born rule geometrically, with a free choice of function. Nothing in the consistency axiom selects it.
 
## 4. Naive spinor weight fails no-signalling
 
A gauge-invariant weight from the Bargmann invariant, Re Tr[Π_a Π_b Π_n] = (1 + a·b + (a+b)·n)/4, is odd in n and gives P(A=+ | a, b) ≠ ½: e.g. κ = 4, b at 30° → 0.864; at 90° → 0.724. So a naive spinor Gibbs weight **signals**. Any spinor rule needs an even (n → −n symmetric) construction.
 
## 5. Conclusions
 
1. The exact quantum law, no-signalling, and Tsirelson saturation are reproducible by this explicit setting-dependent inverse weight. Its Hall cost is only estimated by a finite coplanar search here; its global value is not established. The existence of measurement-dependent singlet models is not new.
2. In this model class, reweighting sign classes permits arbitrary $f(\theta)=P(\mathrm{same})$ while keeping unbiased marginals; this includes PR-box correlations. Quantum admissibility is therefore a further constraint, and the model's inverse design does not explain why $\cos^2(\theta/2)$ should be selected.
3. Spinor/double-cover geometry is the natural *home* of the half-angle, but its use here is circular unless an independent principle selects it.
 
## 6. Open criticisms (please attack)
 
- The lune model is hand-built from the target; it demonstrates the cost of the law, not a mechanism.
- The numerical Hall-cost search uses finite optimizer restarts over 3D setting directions; the global supremum remains uncomputed. Hall's definition is the $L^1$ distance in the cited paper (equivalently twice TV).
- "Spinor link" was tested only in the naive gauge-invariant form. Even-symmetrized or phase-dependent outcome rules are untested.
- Information causality for general f(θ) is not computed. Candidate selection principles (information causality, macroscopic locality, local orthogonality, Tsirelson/Schoenberg-type positivity of the correlation kernel) are untested here.
- Multipartite behaviour, Born rule beyond two outcomes, and all gravity/URG content remain untouched.
 
## 7. Next (ARC-03 candidates)
 
1. Which f(θ) survive information causality / macroscopic locality in this model class? Does cos²(θ/2) come out as the boundary?
2. Even-symmetrized spinor weights: does any gauge-invariant, no-signalling weight produce f(θ) without being fitted?
3. Three-wing extension of the lune model and the diamond-vs-circle monogamy test.
 
