# Formalization of UARS Relational Gravity

**Status:** Working specification of a research hypothesis (Stages 1–5)  
**Repository:** `https://github.com/oleksandr-shvets/uarst/`  
**Companion Supplement:** [`FORMALIZATION–RESULTS.md`](FORMALIZATION–RESULTS.md)

---

## 0. Purpose, Scope, and Methodological Status

**UARS Relational Gravity** is treated in this document as a research hypothesis and a relational-signal interpretation of gravitational effects. The core idea is that gravitational phenomena are described through causal relations between events and the conditions of physical signal propagation on a fundamental spacetime substrate, without adopting the curvature of spacetime itself as a primary ontological object.

This document **does not** claim that the hypothesis is already a proven physical law or a complete replacement for general relativity (GR). All statements are classified by status:
* `[Definition]` — a mathematical or operational definition of a quantity or object.
* `[Axiom/Hypothesis]` — an initial assumption of the UARS model.
* `[Consequence/Derivation]` — a statement obtained from definitions and axioms (detailed derivations are provided in `FORMALIZATION–RESULTS.md`).
* `[Model Limitation]` — an explicit boundary on the applicability of an approximation or analogy.
* `[Falsifiability Criterion]` — a condition under which a specific version of the model is considered falsified.

---

## 1. Stage 1: Axiomatics and Primitive Concepts (Ontological Framework)

### 1.1. Primitive Objects and Relations
* **`DEF-01.1` Set of Events $\mathcal{E}$ `[Definition]`:** A set of elementary physical events $e \in \mathcal{E}$ (acts of interaction, emission, absorption, or local signal registration), primary with respect to any arbitrary coordinate grid.
* **`DEF-01.2` Causal Relation $\prec$ `[Definition]`:** A binary relation on $\mathcal{E}$, where $e_1 \prec e_2$ means that event $e_1$ can causally influence event $e_2$ via the propagation of a physical signal.
* **`DEF-01.3` Signal and Causal Path $\gamma$ `[Definition]`:** A signal $s$ is a physical carrier of a causal transition; a causal path $\gamma = (e_0 \prec e_1 \prec \dots \prec e_k)$ is an ordered sequence of causally connected events and transitions.
* **`DEF-01.4` Causal Condition Parameters $\Phi$ `[Definition]`:** A set of local and nonlocal characteristics of the causal medium / substrate that determine signal propagation conditions.

### 1.2. Basic Axioms
* **`AX-01.1` Primacy of Causality `[Axiom/Hypothesis]`:** The fundamental level of description is the causal structure $(\mathcal{E}, \prec)$ and signal propagation conditions $\Phi$, rather than a pre-assigned global curved spacetime metric.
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
* **`LIM-02.1` Limit of the Scalar Optical Analogy `[Model Limitation]`:** The relation $n_{\mathrm{eff}} = c_0 / c_g$ is a parameterization / ray analogy dependent on the choice of coordinates (when $c_g$ is a coordinate speed). A variable propagation speed on its own does not exhaust the full tensor structure of the gravitational field.

### 2.3. Reconstruction of Effective Interval and Metric $g_{\mathrm{eff}}$
* **`DEF-02.3` Effective Metric $g_{\mathrm{eff}}$ `[Definition]`:** The effective interval is consistent with causal signal boundaries and conditions $\Phi$, and in coordinates $x^{\mu}$ is expressed as
  $$\mathrm{d}s_{\mathrm{eff}}^2 = g_{\mathrm{eff}}(\Phi, c_g)_{\mu\nu}\,\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}.$$
* **`AX-02.1` Coordinate Consistency of Reconstruction `[Axiom/Hypothesis]`:** Under a coordinate transformation $x^{\mu} \mapsto \tilde{x}^{\alpha}(x)$, the effective metric transforms as a tensor:
  $$\tilde{g}_{\mathrm{eff}}(\alpha\beta) = \frac{\partial x^{\mu}}{\partial \tilde{x}^{\alpha}} \frac{\partial x^{\nu}}{\partial \tilde{x}^{\beta}} g_{\mathrm{eff}}(\mu\nu).$$

---

## 3. Stage 3: Limiting Transitions and Comparison with SR and GR

* **`PROP-03.1` Limiting Transition to Special Relativity (SR) `[Consequence/Derivation]`:** In a homogeneous and stationary regime ($\Phi = \text{const}$, flat effective metric in inertial coordinates), invariance of causal order is preserved for causally connected events, while the relativity of coordinate simultaneity for spacelike-separated events is explained by differences in coordinate reconstructions without violating causality.
* **`PROP-03.2` Local Equivalence Principle `[Consequence/Derivation]`:** In a sufficiently small local region, a uniform gravitational field and uniform acceleration are locally indistinguishable by local measurements; beyond the local approximation, inhomogeneity and tidal differences arise.
* **`PROP-03.3` Weak Field and Standard Tests `[Consequence/Derivation]`:** In the weak field, the model via $g_{\mathrm{eff}}$ (and corresponding approximations for $n_{\mathrm{eff}}$) should reproduce light deflection, signal time delay, and agree with equations of motion in the weak-field limit of GR.
* **`LIM-03.1` Incomplete Equivalence from the Weak Field `[Model Limitation]`:** Reproducing weak-field effects or specific optical analogies does not automatically prove identity with GR in strong fields or in all dynamical regimes.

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
* **`FALS-02` Failure to Reproduce Basic SR and Weak-Field Tests `[Falsifiability Criterion]`:** The model is falsified if, within its stated domain of applicability, it fails to reproduce verified SR effects or standard weak-field tests of gravity (light deflection, signal delay) within observational uncertainties.
* **`FALS-03` Inconsistency Between Causal Cones and $g_{\mathrm{eff}}$ `[Falsifiability Criterion]`:** A version is falsified if the reconstructed metric $g_{\mathrm{eff}}$ defines causal boundaries that contradict the original causal relation $\prec$.
* **`FALS-04` Failure of Tensor / Complete Description Beyond Simple Optics `[Falsifiability Criterion]`:** An implementation that reduces to a simple scalar $n_{\mathrm{eff}} = c_0 / c_g$ is falsified as a complete theory of gravity if it cannot describe tensor gravitational effects in regimes where a simple optical analogy is insufficient.

---

## 5. Stage 5: Documentation and Status Registry

All detailed mathematical derivations, step-by-step checks of the definition $n_{\mathrm{eff}} = c_0 / c_g$, the propagation time functional, coordinate transformations, and limiting cases are collected in the separate document **`FORMALIZATION–RESULTS.md`**.

| ID | Statement Title | Status | Dependencies |
| :--- | :--- | :--- | :--- |
| `DEF-01.1`–`01.4` | Events $\mathcal{E}$, order $\prec$, paths $\gamma$, conditions $\Phi$ | `[Definition]` | — |
| `AX-01.1`–`01.4` | Primacy of causality, invariance, distinction of quantities | `[Axiom/Hypothesis]` | `DEF-01.1`–`01.4` |
| `DEF-02.1`–`02.3` | Causal sets, $n_{\mathrm{eff}} = c_0 / c_g$, metric $g_{\mathrm{eff}}$ | `[Definition]` | `DEF-01.1`–`01.4`, `AX-01.3` |
| `PROP-02.1`–`02.2` | Causal boundaries, propagation time, and Fermat's principle | `[Consequence/Derivation]` | `DEF-02.1`–`02.2` |
| `LIM-02.1` | Limit of the scalar optical analogy | `[Model Limitation]` | `DEF-02.2`, `PROP-02.2` |
| `AX-02.1` | Coordinate consistency of the effective metric | `[Axiom/Hypothesis]` | `DEF-02.3` |
| `PROP-03.1`–`03.3` | Limiting transitions: SR, local equivalence, weak field | `[Consequence/Derivation]` | Stages 1–2 |
| `LIM-03.1` | Incomplete equivalence from the weak field | `[Model Limitation]` | `PROP-03.3` |
| `AX-04.1`–`04.2` | Update dynamics and causal correctness | `[Axiom/Hypothesis]` | Stages 1–3 |
| `LIM-04.1`–`04.2` | Scalar limit of $n_{\mathrm{eff}}$, strong fields, and discreteness | `[Model Limitation]` | Stages 2–4 |
| `FALS-01`–`04` | Falsifiability criteria for the hypothesis / specific implementations | `[Falsifiability Criterion]` | Stages 1–4 |
