# Formalization of UARS Relational Gravity

**Status:** Working specification of a research hypothesis (Stages 1–5)  
**Repository:** `https://github.com/oleksandr-shvets/acheront`
**Companion Supplement:** [`derivations.md`](derivations.md)

---

## 0. Purpose, Scope, and Methodological Status

**URG v1 is an ontological interpretation of a specified Level-1 model, not a distinct gravity theory.** Its Level-1 baseline is massless Jordan-frame Brans–Dicke gravity (`MODEL-04.1`); the model's local matter and light propagation use the Jordan metric, so locally measured light speed is constant. The older scalar variable-speed ansatz is retained only as a restricted optical toy model. **Level 0** is the atemporal UARS hypothesis described in `README.md`; the explicit toy interface in [`L0-L1-toy-map.md`](L0-L1-toy-map.md) demonstrates one conditional map, while a physically justified emergence mechanism remains open. The Brans–Dicke equations and outputs are established model content, not new dynamics derived by URG.

This document **does not** claim that the hypothesis is already a proven physical law or a complete replacement for general relativity (GR). All statements are classified by status:
* `[Definition]` — a mathematical or operational definition of a quantity or object.
* `[Axiom/Hypothesis]` — an initial assumption of the UARS model.
* `[Consequence/Derivation]` — a statement obtained from definitions and axioms; supporting derivations and checks for selected statements are provided in `derivations.md`.
* `[Consequence/Known Result]` — a standard result from established mathematical physics, with its assumptions stated.
* `[Established GR Result]` — a reference prediction of GR used for comparison; it is not by itself derived by URG.
* `[Benchmark Criterion]` — an observational target against which a specific model version is to be evaluated.
* `[Calibration/Input]` — a parameter value or range selected using observations or matching conditions, not derived from the model's equations.
* `[Model Specification]` / `[Model Equation]` / `[Model Prediction]` — respectively, a declared model choice, its governing equation, and a conditional output of that model. `[Model Prediction]` does not imply novelty relative to the existing physics literature.
* `[Model Decision]` — an explicit choice about what the current model version represents.
* `[Model Requirement]` — a minimum item that each concrete version must specify to be assessable.
* `[Model Limitation]` — an explicit boundary on the applicability of an approximation or analogy.
* `[Falsifiability Criterion]` — a condition under which a specific version of the model is considered falsified.

---

## 1. Stage 1: Axiomatics and Primitive Concepts (Ontological Framework)

### 1.0. Interface to the UARS Ontology
* **`AX-00` Emergence Interface `[Axiom/Hypothesis]`:** There exists a partial map from some admissible L0 structures to an effective event set $\mathcal E$, causal order $\prec$, volume measure, and universal clock observables. This is a conditional existence hypothesis, not derived from the UARS axioms. The explicit order-plus-counting-measure toy map in [`L0-L1-toy-map.md`](L0-L1-toy-map.md) illustrates one partial construction and leaves the physical interpretation and continuum-limit hypothesis open.
* **`MAP-00.1` Order-and-Volume Toy Map `[Model Specification]`:** For the locally finite abstract posets and continuum-limit assumptions in [`L0-L1-toy-map.md`](L0-L1-toy-map.md), map structural order to L1 causal order and scaled counting measure to continuum volume. This map does not derive the structural order, dimension, clock coupling, or Brans–Dicke dynamics.
* **`MAP-00.2` Minkowski-Lattice Sanity Check `[Model Specification]`:** The explicit $\mathbb Z^4$ cone poset in [`L0-L1-toy-map.md`](L0-L1-toy-map.md) maps by coordinate scaling and counting measure to sampled Minkowski spacetime. It is a concrete interface example, but it encodes the target cone and dimension and is not an emergence derivation.
* **`LIM-00` Conditional Character `[Model Limitation]`:** Results of Stages 1–5 are conditional on `AX-00`. They do not constitute evidence for the atemporal substrate, and failure to derive `AX-00` from $\mathcal U$ would not by itself invalidate Stages 1–5 as a description of effective gravitational phenomena.

### 1.1. Primitive Objects and Relations
* **`DEF-01.1` Set of Events $\mathcal{E}$ `[Definition]`:** A set of elementary physical events $e \in \mathcal{E}$ (acts of interaction, emission, absorption, or local signal registration), primary with respect to any arbitrary coordinate grid.
* **`DEF-01.2` Causal Relation $\prec$ `[Definition]`:** On the continuum L1 class in `DEF-01.5`, $e_1 \prec e_2$ iff $e_1\ne e_2$ and a future-directed causal curve connects them. Thus $\prec$ is the strict causal order: irreflexive and transitive; global hyperbolicity excludes causal cycles. The reflexive causal relation is $e_1\preceq e_2$ iff $e_1=e_2$ or $e_1\prec e_2$. A signal restricted to null curves defines the cone boundary, not the whole causal order.
* **`DEF-01.3` Signal and Causal Path $\gamma$ `[Definition]`:** A signal $s$ is a physical carrier of a causal transition; a causal path $\gamma = (e_0 \prec e_1 \prec \dots \prec e_k)$ is an ordered sequence of causally connected events and transitions.
* **`DEF-01.4` Causal Condition Parameters $\Phi$ `[Definition]`:** A set of local and nonlocal characteristics of the causal medium / substrate that determine signal propagation conditions.
* **`DEF-01.5` Continuum L1 Model Class `[Definition]`:** The continuum reconstruction claims in Stages 2–3 are restricted to connected, Hausdorff, second-countable, four-dimensional $C^3$ manifolds $M$ with a time-oriented $C^2$ Lorentzian metric $g$ of signature $(-,+,+,+)$, taken globally hyperbolic for this working model. Events are points of $M$ and $\prec$ is the strict causal order in `DEF-01.2`. This is a sufficient working class, not a claim that every L0 structure has such a limit.

### 1.2. Basic Axioms
* **`AX-01.1` Primacy of Causality `[Axiom/Hypothesis]`:** At the level defined by `AX-00`, the primary description is the causal structure $(\mathcal{E}, \prec)$ and signal propagation conditions $\Phi$, rather than a pre-assigned global curved spacetime metric. The causal structure is itself understood as emergent from the underlying substrate (`AX-00`).
* **`AX-01.2` Invariance of Causal Order `[Axiom/Hypothesis]`:** If $e_1 \prec e_2$, this causal relation and order do not depend on the choice of coordinate systems or observer description. The relativity of coordinate simultaneity applies to spacelike-separated / causally unconnected events and does not replace causal order.
* **`AX-01.3` Distinction of Speeds and Parameters `[Axiom/Hypothesis]`:** The formalism distinguishes between:
  1. local signal propagation speed;
  2. coordinate speed (dependent on the chosen coordinate chart);
  3. effective propagation parameters and geometric reconstruction parameters.
* **`AX-01.4` Methodological Honesty `[Axiom/Hypothesis]`:** Each stage explicitly separates established results of classical physics / GR, working analogies, and hypothetical claims of UARS.

---

## 2. Stage 2: Effective Geometry and Intervals from Causal Structure

### 2.1. Causal Sets and Propagation Boundaries
* **`DEF-02.1` Causal Future and Past `[Definition]`:** For $e \in \mathcal{E}$, use the reflexive causal relation $\preceq$ from `DEF-01.2`:
  $$J^+(e) = \{e' \in \mathcal{E} : e \preceq e'\}, \qquad J^-(e) = \{e' \in \mathcal{E} : e' \preceq e\}.$$
* **`PROP-02.1` Causal Boundaries `[Consequence/Derivation]`:** In the continuum class of `DEF-01.5`, the boundary of the causal future/past is the null cone. A generic abstract partial order need not possess a null-boundary or continuum interpretation.

### 2.2. Effective Propagation Parameters and $n_{\mathrm{eff}} = c_0 / c_g$
* **`DEF-02.2` Effective Index / Propagation Parameter $n_{\mathrm{eff}}$ `[Definition]`:** For a given reference speed $c_0 > 0$ and effective signal propagation speed $c_g = c_g(\Phi, \dots) > 0$, it is defined as:
  $$n_{\mathrm{eff}} \equiv \frac{c_0}{c_g}.$$
* **`PROP-02.2` Propagation Time Functional and Fermat's Principle `[Consequence/Derivation]`:** Along a path $\gamma$ with coordinate path element $\mathrm{d}l$, the effective signal propagation time is written as
  $$T[\gamma] = \int_{\gamma} \frac{\mathrm{d}l}{c_g} = \frac{1}{c_0} \int_{\gamma} n_{\mathrm{eff}}\,\mathrm{d}l,$$
  and the variational condition $\delta T[\gamma] = 0$ describes ray deflection in a static, isotropic scalar-index model, where $\mathrm{d}l$ is arclength in the fixed spatial reference metric and $c_g=c_g(\mathbf{x})$. This scalar form is not the general optical geometry of an arbitrary Lorentzian metric; a general static metric uses an optical spatial metric, and stationary metrics with a shift can require a direction-dependent (Randers) optical functional.
  `[Model Limitation]` The quantities $c_g$, $n_{\mathrm{eff}}$ and the functional $T[\gamma]$ presuppose a notion of duration (clock readings). In the atemporal setting this is available only after the emergence of clock observables (`AX-00`). A partial order $\prec$ alone does not define duration (README §7).
* **`LIM-02.1` Limit of the Scalar Optical Analogy `[Model Limitation]`:** The relation $n_{\mathrm{eff}} = c_0 / c_g$ is a parameterization / ray analogy dependent on the choice of coordinates (when $c_g$ is a coordinate speed). Light rays determine only the conformal class of the metric; with the weak-field temporal component held fixed, light deflection constrains the combination $1+\gamma_{\mathrm{eff}}$, not $\gamma_{\mathrm{eff}}$ independently. Slow-body free fall also depends on $g_{00}$ (equivalently, the Newtonian potential in the stated weak-field gauge). A variable propagation speed on its own does not exhaust the full tensor structure of the gravitational field.

### 2.3. Reconstruction of Effective Interval and Metric $g_{\mathrm{eff}}$
* **`DEF-02.3` Effective Metric $g_{\mathrm{eff}}$ `[Definition]`:** A Lorentzian metric whose null cones coincide with the causal boundaries of $\prec$ (`PROP-02.1`). The causal order fixes only its conformal class. Given a representative $g_0$ of that class, a specified smooth positive four-volume density $\mu$ with known normalization fixes $g_{\mathrm{eff}}=\Omega^2g_0$ through $d\mu=\Omega^4dV_{g_0}$; alternatively, a calibrated universal clock law can fix proper-time normalization. $\Phi$ fixes the factor only after a model supplies an explicit relation. In coordinates $x^{\mu}$ it is expressed as
  $$\mathrm{d}s_{\mathrm{eff}}^2 = g_{\mathrm{eff},\mu\nu}\,\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}.$$
* **`PROP-02.3` Conformal Underdetermination `[Consequence/Known Result]`:** For the continuum spacetime class in `DEF-01.5` (which is stronger than the future/past-distinguishing assumptions used in Malament's reconstruction result), the causal order determines the Lorentzian metric up to $g\mapsto\Omega^2g$, under the theorem's regularity and order-isomorphism conditions (Hawking–King–McCarthy 1976; Malament 1977). In four dimensions, a volume form removes this ambiguity because $dV_{\Omega^2g}=\Omega^4dV_g$. This theorem does not reconstruct a metric from an arbitrary abstract poset without a continuum/regularity hypothesis. In the weak-field parameterization of `BENCH-03.3`, $\gamma_{\mathrm{eff}}$ measures the spatial-curvature contribution relative to the temporal component; for that parameterization light deflection depends on $1+\gamma_{\mathrm{eff}}$.
* **`AX-02.1` Coordinate Consistency of Reconstruction `[Axiom/Hypothesis]`:** Under a coordinate transformation $x^{\mu} \mapsto \tilde{x}^{\alpha}(x)$, the effective metric transforms as a tensor:
  $$\tilde{g}_{\mathrm{eff}}(\alpha\beta) = \frac{\partial x^{\mu}}{\partial \tilde{x}^{\alpha}} \frac{\partial x^{\nu}}{\partial \tilde{x}^{\beta}} g_{\mathrm{eff}}(\mu\nu).$$

---

## 3. Stage 3: Limiting Transitions and Comparison with SR and GR

### 3.1. Homogeneous Limiting Case and Special Relativity (SR)
* **`PROP-03.1` Limiting Transition to Special Relativity (SR) `[Consequence/Derivation]`:** In a homogeneous and stationary regime ($\Phi = \text{const}$, flat effective metric in inertial coordinates), invariance of causal order is preserved for causally connected events, while the relativity of coordinate simultaneity for spacelike-separated events is explained by differences in coordinate reconstructions without violating causality.

### 3.2. Local Equivalence Principle and Local Measurements
* **`GR-03.2` Local Equivalence Principle `[Established GR Result]`:** In a sufficiently small local region, a uniform gravitational field and uniform acceleration are locally indistinguishable by local measurements; beyond the local approximation, inhomogeneity and tidal differences arise. This is a reference result, not a derivation from the Level-0 UARS substrate. The selected BD model's universal Jordan-metric matter coupling is the assumption relevant to its test-body limit.

### 3.3. GR Reference Results and Weak-Field Benchmarks
* **`PROP-03.3` Fermat Ray Equation `[Consequence/Derivation]`:** Under the static, isotropic scalar-index assumptions of `PROP-02.2`, let $\hat{\mathbf t}=d\mathbf r/dl$ be the unit tangent. Stationarity gives $\frac{d}{dl}(n_{\mathrm{eff}}\hat{\mathbf t})=\nabla n_{\mathrm{eff}}$, equivalently $n_{\mathrm{eff}}\frac{d\hat{\mathbf t}}{dl}=\nabla_{\perp}n_{\mathrm{eff}}$. The Euler–Lagrange steps are given in [`derivations.md`](derivations.md) §1.3. This variational result does not derive the GR field equations or establish that a chosen URG model matches the GR tests below.
* **`GR-03.1` Weak-Field GR Reference Results `[Established GR Result]`:** These are comparison targets from standard GR/PPN: light deflection for the metric below with $\gamma=1$ is $4GM/(c_0^2 b)$; static-clock redshift is determined by the ratio of lapse factors; the weak-field Shapiro delay is positive; and slow test bodies accelerate as $\ddot{\mathbf{x}}\simeq-\nabla\Phi_{\mathrm N}$. Their status as established GR results does not make them derivations of URG.
* **`BENCH-03.3` Weak-Field Benchmark Criteria `[Benchmark Criterion]`:** A concrete model must calculate and compare its outputs with the following targets; this entry states tests, not results already obtained by URG:
  1. **Gravitational deflection of light:** for a static spherically symmetric weak field with Newtonian potential $\Phi_{\mathrm{N}}(r) = -GM/r \ll c_0^2$, impact parameter $b \gg r_s = 2GM/c_0^2$, and isotropic effective metric parameterization
     $$\mathrm{d}s_{\mathrm{eff}}^2 \approx -\left(1 + \frac{2\Phi_{\mathrm{N}}}{c_0^2}\right)c_0^2\,\mathrm{d}t^2 + \left(1 - \frac{2\gamma_{\mathrm{eff}}\Phi_{\mathrm{N}}}{c_0^2}\right)\mathrm{d}\mathbf{x}^2,$$
     the standard PPN comparison expression is $\Delta \theta \approx \frac{2(1 + \gamma_{\mathrm{eff}})GM}{c_0^2 b}$; it agrees with the GR reference at $\gamma_{\mathrm{eff}}=1$. A model must determine its own $\gamma$ from its dynamics or declare a calibration.
  2. **Signal time delay:** calculate the signal travel-time difference near a gravitating source from the model metric and compare it with the GR Shapiro-delay result. No URG delay derivation is claimed here.
  3. **Gravitational redshift:** calculate clock frequency ratios from the model's metric and compare them with the GR lapse-ratio result. The generic first-order potential relation is a target, not a consequence of `AX-00`–`AX-04.2` alone.
  4. **Free fall:** derive the slow-body equation of motion from the model's matter coupling and compare it with the GR/Newtonian target $\ddot{\mathbf{x}}\simeq-\nabla\Phi_{\mathrm N}$.
* **`LIM-03.1` Incomplete Equivalence from the Weak Field `[Model Limitation]`:** Reproducing weak-field effects (such as light bending, signal delay, or redshift) or specific optical analogies does **not** automatically prove mathematical or physical identity with GR in strong fields, around rotating/compact sources, or in full dynamical tensor regimes.
* **`LIM-03.2` Calibration of $\gamma_{\mathrm{eff}}$ `[Model Limitation]`:** In the model-independent weak-field parameterization, $\gamma_{\mathrm{eff}}$ is free; setting it to one calibrates light deflection to the GR reference and is not a derivation. In the selected BD baseline, the equations predict $\gamma_{\mathrm{PPN}}=(\omega_{\mathrm{BD}}+1)/(\omega_{\mathrm{BD}}+2)$ conditional on the free coupling $\omega_{\mathrm{BD}}$ (`PRED-04.1`). Choosing that coupling to satisfy Cassini is observational calibration, not a value derived from UARS dynamics (`CAL-04.1`).

---

## 4. Stage 4: Dynamics, Completeness Limits, and Falsifiability Criteria

### 4.1. Dynamics of Causal Structure Updates
* **`AX-04.1` Influence of Matter and Energy on Causal Conditions `[Axiom/Hypothesis]`:** Energy-momentum distribution and physical interactions modify local signal propagation conditions $\Phi$ and/or the structure of causal relations $(\mathcal{E}, \prec)$, inducing a change in the effective geometry $g_{\mathrm{eff}}$. For the concrete baseline specified below, this hypothesis is implemented by massless Jordan-frame Brans–Dicke (BD) scalar–tensor dynamics; it is not derived from Level 0.
* **`AX-04.2` Causal Correctness of Evolution `[Axiom/Hypothesis]`:** The update rule for causal structure must preserve its causal correctness within the physical regime of the model.

### 4.1.1. Concrete L1 Baseline: Massless Jordan-Frame Brans–Dicke
* **`DEC-04.0` URG v1 Model Identity `[Model Decision]`:** URG v1 is the relational-ontology interpretation of the Brans–Dicke L1 baseline below. It introduces no independent gravitational field equation or new physical propagation law. Any future model with distinct dynamics must be versioned separately and state its own action/equations, matter coupling, boundary conditions, and observational discriminants.
* **`MODEL-04.1` Brans–Dicke Baseline `[Model Specification]`:** Adopt the Jordan-frame metric $g_{\mu\nu}=g_{\mathrm{eff},\mu\nu}$, a positive scalar $\phi$, constant coupling $\omega_{\mathrm{BD}}>-3/2$, zero scalar potential, and universal minimal coupling of all matter fields $\psi$ to this same metric. In units $c=1$ and signature $(-,+,+,+)$, the action is
  $$S=\frac{1}{16\pi}\int \mathrm{d}^4x\,\sqrt{-g}\left[\phi R-\frac{\omega_{\mathrm{BD}}}{\phi}\nabla_\mu\phi\nabla^\mu\phi\right]+S_{\mathrm{m}}[g_{\mu\nu},\psi].$$
  This is a concrete, falsifiable L1 model choice, not a derivation of the model from UARS Level 0. Matter follows Jordan-metric geodesics in the test-body limit and obeys $\nabla_\mu T^{\mu\nu}=0$. The scalar is sourced by the trace of the matter stress tensor.
* **`EQ-04.1` Brans–Dicke Field Equations `[Model Equation]`:** With $T_{\mu\nu}=-(2/\sqrt{-g})\delta S_{\mathrm m}/\delta g^{\mu\nu}$ and $T=g^{\mu\nu}T_{\mu\nu}$,
  $$G_{\mu\nu}=\frac{8\pi}{\phi}T_{\mu\nu}+\frac{\omega_{\mathrm{BD}}}{\phi^2}\left(\nabla_\mu\phi\nabla_\nu\phi-\frac12g_{\mu\nu}(\nabla\phi)^2\right)+\frac{1}{\phi}\left(\nabla_\mu\nabla_\nu\phi-g_{\mu\nu}\Box\phi\right),\qquad \Box\phi=\frac{8\pi T}{2\omega_{\mathrm{BD}}+3}.$$
* **`PRED-04.1` Weak-Field PPN Parameters `[Model Prediction]`:** For constant-$\omega_{\mathrm{BD}}$, massless BD with a regular weak-field solution, the equations give $\gamma_{\mathrm{PPN}}=(\omega_{\mathrm{BD}}+1)/(\omega_{\mathrm{BD}}+2)$ and $\beta_{\mathrm{PPN}}=1$. With asymptotic scalar value $\phi_0$, the locally measured Newton constant is $G_N=\phi_0^{-1}(2\omega_{\mathrm{BD}}+4)/(2\omega_{\mathrm{BD}}+3)$ in units $c=1$. These are conditional model outputs, not GR assumptions; matching GR within current precision requires the observationally calibrated large-$\omega_{\mathrm{BD}}$ regime.
* **`CAL-04.1` Brans–Dicke Coupling `[Calibration/Input]`:** $\omega_{\mathrm{BD}}$ is a free constant of this model, not an output of its field equations or of UARS. Using the commonly quoted Cassini scale $|\gamma-1|\lesssim2.3\times10^{-5}$ gives $\omega_{\mathrm{BD}}\gtrsim4.35\times10^4$ for massless constant-coupling BD. The source reports $\gamma-1=(2.1\pm2.3)\times10^{-5}$ at $1\sigma$; the quoted limit is an approximate uncertainty-scale bound, not a 95% interval. No unique $\omega_{\mathrm{BD}}$ is inferred here.
* **`PRED-04.2` Shapiro Delay, Redshift, and Orbits `[Model Prediction]`:** The weak-field one-way Shapiro delay is derived in `derivations.md` §4.3; the Cassini-scale bound limits its logarithmic coefficient relative to GR to about $1.15\times10^{-5}$. For static observers in a stationary metric, $\nu_r/\nu_e=\sqrt{[-g_{00}(e)]/[-g_{00}(r)]}$; the weak-field redshift follows from the metric sourced by the BD equations. Test bodies follow timelike geodesics of the Jordan metric. At first post-Newtonian order the periapsis advance is $\Delta\varpi=\frac{2+2\gamma_{\mathrm{PPN}}-\beta_{\mathrm{PPN}}}{3}\frac{6\pi G_N M}{a(1-e^2)c^2}$, with $G_N$ the locally measured Newton constant; strong-field bodies can require scalar sensitivities and are outside this formula's scope.
* **`PRED-04.3` Wave Sector `[Model Prediction]`:** In the massless, zero-potential model, the tensor modes and the scalar mode have luminal characteristics in vacuum in the geometric-optics limit; matter and electromagnetic signals couple to the same Jordan metric. The theory therefore predicts local gravitational-wave speed $c$ at this level, while allowing an additional scalar polarization and scalar radiation. This baseline does not implement a varying locally measured light speed.
* **`LIM-04.3` Interpretation Boundary `[Model Limitation]`:** Brans–Dicke supplies a standard metric scalar–tensor dynamics for testing URG at L1. It does not derive causal propagation from an atemporal substrate and does not by itself establish a physical medium or variable local signal speed. The previous fixed-spatial-metric/lapse-only ansatz remains a restricted toy model and is not this baseline.

### 4.2. Points of Potential Divergence from GR and Simple Models
* **`LIM-04.1` Scalar Limit of $n_{\mathrm{eff}}$ `[Model Limitation]`:** Models with only scalar speed inhomogeneity can diverge from the full tensor metric of GR in regimes with significant tensor anisotropy, rotation, or complex wave modes.
* **`LIM-04.2` Strong Fields and Potential Discreteness `[Model Limitation]`:** In strong-field regimes or at scales where discreteness of the causal substrate manifests (if postulated in a specific version), deviations from the continuous metric picture of GR are possible.

### 4.3. Falsifiability Criteria
* **`FALS-01` Violation of Invariance of Causal Order `[Falsifiability Criterion]`:** A specific implementation is falsified if, for causally connected events $e_1 \prec e_2$, the causal order becomes dependent on the choice of coordinates or observer.
* **`FALS-02` Failure to Reproduce Basic SR and Weak-Field Tests `[Falsifiability Criterion]`:** The model is falsified if, within its stated domain of applicability, it fails to reproduce verified SR effects or standard weak-field tests of gravity (light deflection, signal delay, redshift, or weak-field free fall) within observational uncertainties.
* **`FALS-03` Inconsistency Between Causal Cones and $g_{\mathrm{eff}}$ `[Falsifiability Criterion]`:** A version is falsified if the reconstructed metric $g_{\mathrm{eff}}$ defines causal boundaries that contradict the original causal relation $\prec$.
* **`FALS-04` Failure of Tensor / Complete Description Beyond Simple Optics `[Falsifiability Criterion]`:** An implementation that reduces to a simple scalar $n_{\mathrm{eff}} = c_0 / c_g$ is falsified as a complete theory of gravity if it cannot describe tensor gravitational effects in regimes where a simple optical analogy is insufficient.
* **`FALS-05` Fixed Parametrized-Post-Newtonian Parameters `[Falsifiability Criterion]`:** A version that derives PPN parameters from its dynamics (`AX-04.1`) is falsified if its predicted $\gamma$ or $\beta$ conflicts with observational results under the same parameter assumptions and statistical convention. Cassini reported $\gamma-1=(2.1\pm2.3)\times10^{-5}$, with the quoted uncertainty at $1\sigma$ ([Bertotti, Iess & Tortora 2003](https://www.nature.com/articles/nature01997)); the often-used $2.3\times10^{-5}$ figure is this uncertainty scale, not a 95% interval. MESSENGER reported $\beta-1=(-1.6\pm1.8)\times10^{-5}$ as a formal covariance uncertainty under its metric-theory parameterization; the paper states the GR value lies within $1\sigma$ and discusses correlations/model sensitivity ([Genova et al. 2018](https://www.nature.com/articles/s41467-017-02558-1)). A 2025 analysis quotes the looser $|\beta-1|\lesssim8\times10^{-5}$ scale but does not specify a confidence level in that summary; do not treat it as a 95% interval ([de Mora Losada et al. 2025](https://www.aanda.org/articles/aa/pdf/2025/02/aa52814-24.pdf)).
* **`FALS-06` Gravitomagnetic Effects `[Falsifiability Criterion]`:** A version that purports to describe rotating sources or precision terrestrial tests, but has no gravitomagnetic/vector sector (for example, it restricts the metric to a pure scalar refractive index with no relevant off-diagonal $g_{0i}$ terms), is falsified if it cannot reproduce observed Sagnac and frame-dragging effects, including measurements with LAGEOS and Gravity Probe B. The companion supplement does not define the proposed time-connection curvature $F$, so this criterion is stated in terms of the metric sector instead.
* **`FALS-07` Tensor Gravitational-Wave Propagation Speed `[Falsifiability Criterion]`:** Every version in which signal speed depends on $\Phi$ must state how those conditions affect the tensor gravitational-wave characteristic cone and compare its prediction with the GW170817/GRB 170817A bound $-3\times10^{-15}\le(v_{T}-c_0)/c_0\le7\times10^{-16}$. This bound concerns the detected tensor signal and depends on assumptions about intrinsic emission delay and propagation; it does not by itself constrain every additional scalar mode or its amplitude ([LIGO/Virgo et al. 2017](https://arxiv.org/abs/1710.05834)).
* **`FALS-08` Static-Vacuum Field Equations `[Falsifiability Criterion]`:** A version adopting the static-vacuum threading ansatz is falsified if, in its vacuum domain and with its stated sign and variable conventions, the fields fail to satisfy $R^{(3)}+3\omega^2=0$ and $D^2N+N\omega^2=0$. The version must define $R^{(3)}$, $\omega$, $D$, and $N$ as part of the ansatz before this criterion can be evaluated.

### 4.4. Model-Version Reporting Requirement
* **`REQ-04.1` Predictions and Observational Discriminants `[Model Requirement]`:** Each concrete version of the model must state (i) which GR predictions it reproduces and to what accuracy; (ii) at least one observable quantity for which it predicts a difference from GR; and (iii) how existing observations constrain that difference. Without item (ii), the version has no stated observational discriminator and does not answer `README.md` Q9.

---

## 5. Stage 5: Documentation and Status Registry

The status distinctions are deliberate: `GR-03.1`–`03.2` record established comparison results; `BENCH-03.3` lists calculations/tests required of a concrete model; `CAL-04.1` records an observationally constrained input; and `PRED-04.1`–`04.3` record conditional outputs of the selected Brans–Dicke equations. Selected derivations and checks are collected in **`derivations.md`**, including weak-field Shapiro delay and a static scalar-profile estimate. Source-dependent scalar-wave amplitudes and a fit to a particular tracking dataset remain future work.

| ID | Statement Title | Status | Dependencies |
| :--- | :--- | :--- | :--- |
| `AX-00` | Conditional L0-to-L1 emergence interface | `[Axiom/Hypothesis]` | — |
| `MAP-00.1` | Locally finite order-plus-volume toy map | `[Model Specification]` | `AX-00`, `DEF-01.5` |
| `MAP-00.2` | Explicit Minkowski-lattice sanity-check map | `[Model Specification]` | `MAP-00.1`, `DEF-01.5` |
| `LIM-00` | Conditional character of Stages 1–5 | `[Model Limitation]` | `AX-00` |
| `DEF-01.1`–`01.5` | Events $\mathcal{E}$, order $\prec$, paths $\gamma$, conditions $\Phi$, continuum L1 class | `[Definition]` | — |
| `AX-01.1`–`01.4` | Primacy of causality, invariance, distinction of quantities | `[Axiom/Hypothesis]` | `AX-00`, `DEF-01.1`–`01.5` |
| `DEF-02.1`–`02.3` | Causal sets, $n_{\mathrm{eff}} = c_0 / c_g$, metric $g_{\mathrm{eff}}$ | `[Definition]` | `DEF-01.1`–`01.5`, `AX-01.3` |
| `PROP-02.1`–`02.2` | Causal boundaries, propagation time, and Fermat's principle | `[Consequence/Derivation]` | `DEF-02.1`–`02.2` |
| `PROP-02.3` | Conformal underdetermination of the metric | `[Consequence/Known Result]` | `DEF-02.1`, `AX-00` |
| `LIM-02.1` | Limit of the scalar optical analogy | `[Model Limitation]` | `DEF-02.2`, `PROP-02.2`–`02.3` |
| `AX-02.1` | Coordinate consistency of the effective metric | `[Axiom/Hypothesis]` | `DEF-02.3` |
| `PROP-03.1`, `PROP-03.3` | Homogeneous SR limit and Fermat ray equation | `[Consequence/Derivation]` | Stages 1–2 |
| `GR-03.1`–`03.2` | Weak-field and local-equivalence GR reference results | `[Established GR Result]` | GR / PPN framework |
| `BENCH-03.3` | Tests for a specific model: deflection, delay, redshift, free fall | `[Benchmark Criterion]` | `DEF-02.3`, `GR-03.1` |
| `LIM-03.1` | Incomplete equivalence from the weak field | `[Model Limitation]` | `PROP-03.3`, `BENCH-03.3` |
| `LIM-03.2` | Calibration of model-independent $\gamma_{\mathrm{eff}}$ | `[Model Limitation]` | `BENCH-03.3`, `AX-04.1`, `PRED-04.1`, `CAL-04.1` |
| `AX-04.1`–`04.2` | Update dynamics and causal correctness | `[Axiom/Hypothesis]` | Stages 1–3 |
| `DEC-04.0` | URG v1 is an interpretation of the Brans–Dicke L1 baseline | `[Model Decision]` | `AX-00`, `MODEL-04.1` |
| `MODEL-04.1`, `EQ-04.1` | Massless Jordan-frame Brans–Dicke baseline and field equations | `[Model Specification]`, `[Model Equation]` | `DEC-04.0`, `DEF-02.3` |
| `CAL-04.1` | Observationally calibrated Brans–Dicke coupling range | `[Calibration/Input]` | `PRED-04.1`, Cassini |
| `PRED-04.1`–`04.3` | BD PPN, Shapiro/redshift/orbit, and wave-sector predictions | `[Model Prediction]` | `MODEL-04.1`, `EQ-04.1` |
| `LIM-04.1`–`04.2` | Scalar limit of $n_{\mathrm{eff}}$, strong fields, and discreteness | `[Model Limitation]` | Stages 2–4 |
| `LIM-04.3` | Interpretation boundary for BD as an L1 model | `[Model Limitation]` | `MODEL-04.1` |
| `FALS-01`–`08` | Falsifiability criteria for the hypothesis / specific implementations | `[Falsifiability Criterion]` | Stages 1–4 |
| `REQ-04.1` | Predictions and observational discriminants for each model version | `[Model Requirement]` | `BENCH-03.3`, `FALS-01`–`08` |
