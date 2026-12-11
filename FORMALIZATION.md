# Formalization of UARS Relational Gravity

**Status:** Working specification of a research hypothesis (Stages 1–5)  
**Repository:** `https://github.com/oleksandr-shvets/acheront`
**Companion Supplement:** [`derivations.md`](derivations.md)

---

## 0. Purpose, Scope, and Methodological Status

**UARS Relational Gravity** is treated in this document as a research hypothesis and a relational-signal interpretation of gravitational effects. The core idea is that gravitational phenomena are described through causal relations between events and the conditions of physical signal propagation, without adopting the curvature of spacetime itself as a primary ontological object. The formalism is stated at the level of an *emergent* causal event structure $(\mathcal E,\prec)$ with signal-propagation conditions $\Phi$. It is conditional on the existence of this level and does **not** assume spacetime to be fundamental. The derivation of $(\mathcal E,\prec)$ from the atemporal substrate of the UARS ontology (see `README.md`, questions Q4–Q5) is an open problem and is not attempted here. Its benchmark calculations use the effective description within standard GR; they do not address Level 0.

This document **does not** claim that the hypothesis is already a proven physical law or a complete replacement for general relativity (GR). All statements are classified by status:
* `[Definition]` — a mathematical or operational definition of a quantity or object.
* `[Axiom/Hypothesis]` — an initial assumption of the UARS model.
* `[Consequence/Derivation]` — a statement obtained from definitions and axioms; supporting derivations and checks for selected statements are provided in `derivations.md`.
* `[Consequence/Known Result]` — a standard result from established mathematical physics, with its assumptions stated.
* `[Benchmark Criterion]` — an observational target against which a specific model version is to be evaluated.
* `[Model Requirement]` — a minimum item that each concrete version must specify to be assessable.
* `[Model Limitation]` — an explicit boundary on the applicability of an approximation or analogy.
* `[Falsifiability Criterion]` — a condition under which a specific version of the model is considered falsified.

---

## 1. Stage 1: Axiomatics and Primitive Concepts (Ontological Framework)

### 1.0. Interface to the UARS Ontology
* **`AX-00` Emergence Interface `[Axiom/Hypothesis]`:** There exists a level of description at which the atemporal substrate $\mathcal U$ admits an effective event set $\mathcal E$, a partial order $\prec$, and local clock observables (proper-time readings along causal paths). All statements of Stages 1–5 refer to this level. *Status: not derived from $\mathcal U$; this is the principal open interface between the two layers of the programme.*
* **`LIM-00` Conditional Character `[Model Limitation]`:** Results of Stages 1–5 are conditional on `AX-00`. They do not constitute evidence for the atemporal substrate, and failure to derive `AX-00` from $\mathcal U$ would not by itself invalidate Stages 1–5 as a description of effective gravitational phenomena.

### 1.1. Primitive Objects and Relations
* **`DEF-01.1` Set of Events $\mathcal{E}$ `[Definition]`:** A set of elementary physical events $e \in \mathcal{E}$ (acts of interaction, emission, absorption, or local signal registration), primary with respect to any arbitrary coordinate grid.
* **`DEF-01.2` Causal Relation $\prec$ `[Definition]`:** A binary relation on $\mathcal{E}$, where $e_1 \prec e_2$ means that event $e_1$ can causally influence event $e_2$ via the propagation of a physical signal.
* **`DEF-01.3` Signal and Causal Path $\gamma$ `[Definition]`:** A signal $s$ is a physical carrier of a causal transition; a causal path $\gamma = (e_0 \prec e_1 \prec \dots \prec e_k)$ is an ordered sequence of causally connected events and transitions.
* **`DEF-01.4` Causal Condition Parameters $\Phi$ `[Definition]`:** A set of local and nonlocal characteristics of the causal medium / substrate that determine signal propagation conditions.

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
* **`DEF-02.1` Causal Future and Past `[Definition]`:** For $e \in \mathcal{E}$, the sets are defined as
  $$J^+(e) = \{e' \in \mathcal{E} : e \prec e'\}, \qquad J^-(e) = \{e' \in \mathcal{E} : e' \prec e\}.$$
* **`PROP-02.1` Causal Boundaries `[Consequence/Derivation]`:** Limiting causal signals define causal boundaries (analogous to light cones / null surfaces), separating events into causally reachable and spacelike-separated.

### 2.2. Effective Propagation Parameters and $n_{\mathrm{eff}} = c_0 / c_g$
* **`DEF-02.2` Effective Index / Propagation Parameter $n_{\mathrm{eff}}$ `[Definition]`:** For a given reference speed $c_0 > 0$ and effective signal propagation speed $c_g = c_g(\Phi, \dots) > 0$, it is defined as:
  $$n_{\mathrm{eff}} \equiv \frac{c_0}{c_g}.$$
* **`PROP-02.2` Propagation Time Functional and Fermat's Principle `[Consequence/Derivation]`:** Along a path $\gamma$ with coordinate path element $\mathrm{d}l$, the effective signal propagation time is written as
  $$T[\gamma] = \int_{\gamma} \frac{\mathrm{d}l}{c_g} = \frac{1}{c_0} \int_{\gamma} n_{\mathrm{eff}}\,\mathrm{d}l,$$
  and the variational condition $\delta T[\gamma] = 0$ describes ray deflection in spatially inhomogeneous conditions of $n_{\mathrm{eff}}$.
  `[Model Limitation]` The quantities $c_g$, $n_{\mathrm{eff}}$ and the functional $T[\gamma]$ presuppose a notion of duration (clock readings). In the atemporal setting this is available only after the emergence of clock observables (`AX-00`). A partial order $\prec$ alone does not define duration (README §7).
* **`LIM-02.1` Limit of the Scalar Optical Analogy `[Model Limitation]`:** The relation $n_{\mathrm{eff}} = c_0 / c_g$ is a parameterization / ray analogy dependent on the choice of coordinates (when $c_g$ is a coordinate speed). Light rays determine only the conformal class of the metric; with the weak-field temporal component held fixed, light deflection constrains the combination $1+\gamma_{\mathrm{eff}}$, not $\gamma_{\mathrm{eff}}$ independently. Slow-body free fall also depends on $g_{00}$ (equivalently, the Newtonian potential in the stated weak-field gauge). A variable propagation speed on its own does not exhaust the full tensor structure of the gravitational field.

### 2.3. Reconstruction of Effective Interval and Metric $g_{\mathrm{eff}}$
* **`DEF-02.3` Effective Metric $g_{\mathrm{eff}}$ `[Definition]`:** A Lorentzian metric whose null cones coincide with the causal boundaries of $\prec$ (`PROP-02.1`) and whose conformal factor (equivalently, volume element or proper-time normalization) is fixed by clock observables (`AX-00`) and the propagation conditions $\Phi$. In coordinates $x^{\mu}$ it is expressed as
  $$\mathrm{d}s_{\mathrm{eff}}^2 = g_{\mathrm{eff},\mu\nu}\,\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}.$$
* **`PROP-02.3` Conformal Underdetermination `[Consequence/Known Result]`:** Given $(\mathcal E,\prec)$ alone, or equivalently its signal-cone structure, a Lorentzian metric is determined only up to conformal rescaling $g\to\Omega^2 g$ under the standard regularity and causality assumptions of spacetime reconstruction (Hawking–King–McCarthy 1976; Malament 1977). Fixing the conformal factor requires additional scalar data, such as a volume element or proper-time normalization. In the weak-field parameterization of `BENCH-03.3`, $\gamma_{\mathrm{eff}}$ measures the spatial-curvature contribution relative to the temporal component; for the stated parameterization light deflection depends on $1+\gamma_{\mathrm{eff}}$.
* **`AX-02.1` Coordinate Consistency of Reconstruction `[Axiom/Hypothesis]`:** Under a coordinate transformation $x^{\mu} \mapsto \tilde{x}^{\alpha}(x)$, the effective metric transforms as a tensor:
  $$\tilde{g}_{\mathrm{eff}}(\alpha\beta) = \frac{\partial x^{\mu}}{\partial \tilde{x}^{\alpha}} \frac{\partial x^{\nu}}{\partial \tilde{x}^{\beta}} g_{\mathrm{eff}}(\mu\nu).$$

---

## 3. Stage 3: Limiting Transitions and Comparison with SR and GR

### 3.1. Homogeneous Limiting Case and Special Relativity (SR)
* **`PROP-03.1` Limiting Transition to Special Relativity (SR) `[Consequence/Derivation]`:** In a homogeneous and stationary regime ($\Phi = \text{const}$, flat effective metric in inertial coordinates), invariance of causal order is preserved for causally connected events, while the relativity of coordinate simultaneity for spacelike-separated events is explained by differences in coordinate reconstructions without violating causality.

### 3.2. Local Equivalence Principle and Local Measurements
* **`PROP-03.2` Local Equivalence Principle `[Consequence/Derivation]`:** In a sufficiently small local region, a uniform gravitational field and uniform acceleration are locally indistinguishable by local measurements; beyond the local approximation, inhomogeneity and tidal differences arise.

### 3.3. Light Rays, Weak Fields, and Standard Gravity Tests
* **`PROP-03.3` Weak-Field Effective Geometry and Ray Bending `[Consequence/Derivation]`:** In the weak-field regime—modeled through inhomogeneous signal-propagation conditions $\Phi$, causal structure $(\mathcal{E}, \prec)$, and a reconstructed effective metric $g_{\mathrm{eff}}$—signal trajectories follow $\delta T[\gamma] = 0$ (with ray curvature $\frac{\mathrm{d}}{\mathrm{d}l}\left(n_{\mathrm{eff}}\,\frac{\mathrm{d}\mathbf{r}}{\mathrm{d}l}\right) = \nabla_{\perp} n_{\mathrm{eff}}$ in the ray parameterization) and connect to the weak-field limit of GR.
* **`BENCH-03.3` Weak-Field Benchmark Criteria `[Benchmark Criterion]`:** A concrete UARS realization in the weak-field limit is evaluated against four standard benchmarks:
  1. **Gravitational deflection of light:** for a static spherically symmetric weak field with Newtonian potential $\Phi_{\mathrm{N}}(r) = -GM/r \ll c_0^2$, impact parameter $b \gg r_s = 2GM/c_0^2$, and isotropic effective metric parameterization
     $$\mathrm{d}s_{\mathrm{eff}}^2 \approx -\left(1 + \frac{2\Phi_{\mathrm{N}}}{c_0^2}\right)c_0^2\,\mathrm{d}t^2 + \left(1 - \frac{2\gamma_{\mathrm{eff}}\Phi_{\mathrm{N}}}{c_0^2}\right)\mathrm{d}\mathbf{x}^2,$$
     the deflection angle takes the form $\Delta \theta_{\mathrm{eff}} \approx \frac{2(1 + \gamma_{\mathrm{eff}})\,GM}{c_0^2 b}$, matching the GR weak-field deflection $\frac{4GM}{c_0^2 b}$ when $\gamma_{\mathrm{eff}} = 1$.
  2. **Signal time delay:** the propagation functional $T[\gamma]$ derived from $g_{\mathrm{eff}}$ and causal paths $\prec$ yields a positive delay $\Delta t_{\mathrm{signal}} = t_{\mathrm{eff}} - t_{\mathrm{ref}} > 0$ past a gravitating source consistent with weak-field observations.
  3. **Gravitational redshift / frequency shift:** signals transmitted between causally ordered events $e_{\mathrm{em}} \prec e_{\mathrm{rec}}$ across differing background conditions $\Phi$ reproduce $\Delta \nu / \nu \approx \Delta \Phi_{\mathrm{N}} / c_0^2$ to first order.
  4. **Free-fall / geodesic motion:** slow test-body motion in the weak-field limit reduces to $\ddot{\mathbf{x}} \approx -\nabla \Phi_{\mathrm{N}}$ along timelike/causal paths.
* **`LIM-03.1` Incomplete Equivalence from the Weak Field `[Model Limitation]`:** Reproducing weak-field effects (such as light bending, signal delay, or redshift) or specific optical analogies does **not** automatically prove mathematical or physical identity with GR in strong fields, around rotating/compact sources, or in full dynamical tensor regimes.
* **`LIM-03.2` Calibration of $\gamma_{\mathrm{eff}}$ `[Model Limitation]`:** In the current version, $\gamma_{\mathrm{eff}}$ is a free parameter; the GR benchmark in `BENCH-03.3` holds for $\gamma_{\mathrm{eff}}=1$ by assumption. A version that does not derive $\gamma_{\mathrm{eff}}$ from its dynamics (`AX-04.1`) is calibrated to the GR result, not a derivation of it.

---

## 4. Stage 4: Dynamics, Completeness Limits, and Falsifiability Criteria

### 4.1. Dynamics of Causal Structure Updates
* **`AX-04.1` Influence of Matter and Energy on Causal Conditions `[Axiom/Hypothesis]`:** Energy-momentum distribution and physical interactions modify local signal propagation conditions $\Phi$ and/or the structure of causal relations $(\mathcal{E}, \prec)$, inducing a change in the effective geometry $g_{\mathrm{eff}}$.
* **`AX-04.2` Causal Correctness of Evolution `[Axiom/Hypothesis]`:** The update rule for causal structure must preserve its causal correctness within the physical regime of the model.

### 4.2. Points of Potential Divergence from GR and Simple Models
* **`LIM-04.1` Scalar Limit of $n_{\mathrm{eff}}$ `[Model Limitation]`:** Models with only scalar speed inhomogeneity can diverge from the full tensor metric of GR in regimes with significant tensor anisotropy, rotation, or complex wave modes.
* **`LIM-04.2` Strong Fields and Potential Discreteness `[Model Limitation]`:** In strong-field regimes or at scales where discreteness of the causal substrate manifests (if postulated in a specific version), deviations from the continuous metric picture of GR are possible.

### 4.3. Falsifiability Criteria
* **`FALS-01` Violation of Invariance of Causal Order `[Falsifiability Criterion]`:** A specific implementation is falsified if, for causally connected events $e_1 \prec e_2$, the causal order becomes dependent on the choice of coordinates or observer.
* **`FALS-02` Failure to Reproduce Basic SR and Weak-Field Tests `[Falsifiability Criterion]`:** The model is falsified if, within its stated domain of applicability, it fails to reproduce verified SR effects or standard weak-field tests of gravity (light deflection, signal delay, redshift, or weak-field free fall) within observational uncertainties.
* **`FALS-03` Inconsistency Between Causal Cones and $g_{\mathrm{eff}}$ `[Falsifiability Criterion]`:** A version is falsified if the reconstructed metric $g_{\mathrm{eff}}$ defines causal boundaries that contradict the original causal relation $\prec$.
* **`FALS-04` Failure of Tensor / Complete Description Beyond Simple Optics `[Falsifiability Criterion]`:** An implementation that reduces to a simple scalar $n_{\mathrm{eff}} = c_0 / c_g$ is falsified as a complete theory of gravity if it cannot describe tensor gravitational effects in regimes where a simple optical analogy is insufficient.
* **`FALS-05` Fixed Parametrized-Post-Newtonian Parameters `[Falsifiability Criterion]`:** A version that derives PPN parameters from its dynamics (`AX-04.1`) is falsified if its predicted $\gamma$ or $\beta$ lies outside current observational bounds. The Cassini analysis (2003) reports $\gamma-1=(-1.3\pm5.2)\times10^{-5}$ ([NASA technical record](https://ntrs.nasa.gov/citations/20060044277)); a 2025 Solar-System analysis gives $|\beta-1|\lesssim8\times10^{-5}$ ([2025 analysis](https://www.aanda.org/articles/aa/abs/2025/02/aa52814-24/aa52814-24.html)). These bounds apply to the stated PPN framework and experimental analyses.
* **`FALS-06` Gravitomagnetic Effects `[Falsifiability Criterion]`:** A version that purports to describe rotating sources or precision terrestrial tests, but has no gravitomagnetic/vector sector (for example, it restricts the metric to a pure scalar refractive index with no relevant off-diagonal $g_{0i}$ terms), is falsified if it cannot reproduce observed Sagnac and frame-dragging effects, including measurements with LAGEOS and Gravity Probe B. The companion supplement does not define the proposed time-connection curvature $F$, so this criterion is stated in terms of the metric sector instead.
* **`FALS-07` Gravitational-Wave Propagation Speed `[Falsifiability Criterion]`:** Every version in which signal speed depends on $\Phi$ must state whether and how those conditions affect gravitational-wave propagation, and give the resulting speed. A version is falsified if its predicted fractional difference from the local speed of light falls outside the GW170817/GRB 170817A bound $-3\times10^{-15}\le(v_{\mathrm{GW}}-c_0)/c_0\le7\times10^{-16}$, subject to the assumed source emission delay and propagation model (2017 discovery analysis, [LIGO/Virgo collaboration paper](https://arxiv.org/abs/1710.05834)).
* **`FALS-08` Static-Vacuum Field Equations `[Falsifiability Criterion]`:** A version adopting the static-vacuum threading ansatz is falsified if, in its vacuum domain and with its stated sign and variable conventions, the fields fail to satisfy $R^{(3)}+3\omega^2=0$ and $D^2N+N\omega^2=0$. The version must define $R^{(3)}$, $\omega$, $D$, and $N$ as part of the ansatz before this criterion can be evaluated.

### 4.4. Model-Version Reporting Requirement
* **`REQ-04.1` Predictions and Observational Discriminants `[Model Requirement]`:** Each concrete version of the model must state (i) which GR predictions it reproduces and to what accuracy; (ii) at least one observable quantity for which it predicts a difference from GR; and (iii) how existing observations constrain that difference. Without item (ii), the version has no stated observational discriminator and does not answer `README.md` Q9.

---

## 5. Stage 5: Documentation and Status Registry

Selected derivations and checks—including the $n_{\mathrm{eff}}$ parameterization, propagation-time functional, ray equation, coordinate transformations, and weak-field light deflection—are collected in **`derivations.md`**. The weak-field delay, redshift, and free-fall entries are currently benchmark statements; the supplement does not derive them from a model dynamics law.

| ID | Statement Title | Status | Dependencies |
| :--- | :--- | :--- | :--- |
| `AX-00` | Emergence interface to the UARS ontology | `[Axiom/Hypothesis]` | — |
| `LIM-00` | Conditional character of Stages 1–5 | `[Model Limitation]` | `AX-00` |
| `DEF-01.1`–`01.4` | Events $\mathcal{E}$, order $\prec$, paths $\gamma$, conditions $\Phi$ | `[Definition]` | — |
| `AX-01.1`–`01.4` | Primacy of causality, invariance, distinction of quantities | `[Axiom/Hypothesis]` | `AX-00`, `DEF-01.1`–`01.4` |
| `DEF-02.1`–`02.3` | Causal sets, $n_{\mathrm{eff}} = c_0 / c_g$, metric $g_{\mathrm{eff}}$ | `[Definition]` | `DEF-01.1`–`01.4`, `AX-01.3` |
| `PROP-02.1`–`02.2` | Causal boundaries, propagation time, and Fermat's principle | `[Consequence/Derivation]` | `DEF-02.1`–`02.2` |
| `PROP-02.3` | Conformal underdetermination of the metric | `[Consequence/Known Result]` | `DEF-02.1`, `AX-00` |
| `LIM-02.1` | Limit of the scalar optical analogy | `[Model Limitation]` | `DEF-02.2`, `PROP-02.2`–`02.3` |
| `AX-02.1` | Coordinate consistency of the effective metric | `[Axiom/Hypothesis]` | `DEF-02.3` |
| `PROP-03.1`–`03.3` | Limiting transitions: SR, local equivalence, weak field & ray bending | `[Consequence/Derivation]` | Stages 1–2 |
| `BENCH-03.3` | Weak-field benchmark criteria (deflection, delay, redshift, free fall) | `[Benchmark Criterion]` | `DEF-02.3`, `PROP-03.3` |
| `LIM-03.1` | Incomplete equivalence from the weak field | `[Model Limitation]` | `PROP-03.3`, `BENCH-03.3` |
| `LIM-03.2` | Calibration of $\gamma_{\mathrm{eff}}$ | `[Model Limitation]` | `BENCH-03.3`, `AX-04.1` |
| `AX-04.1`–`04.2` | Update dynamics and causal correctness | `[Axiom/Hypothesis]` | Stages 1–3 |
| `LIM-04.1`–`04.2` | Scalar limit of $n_{\mathrm{eff}}$, strong fields, and discreteness | `[Model Limitation]` | Stages 2–4 |
| `FALS-01`–`08` | Falsifiability criteria for the hypothesis / specific implementations | `[Falsifiability Criterion]` | Stages 1–4 |
| `REQ-04.1` | Predictions and observational discriminants for each model version | `[Model Requirement]` | `BENCH-03.3`, `FALS-01`–`08` |
