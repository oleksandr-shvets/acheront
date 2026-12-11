# Supplement to Formalization: Derivations and Limiting Cases

**Main Specification:** [`FORMALIZATION.md`](FORMALIZATION.md)  

This supplement collects step-by-step derivations, identities, and analyses of limiting regimes for the **UARS Relational Gravity** hypothesis in accordance with the statements in `FORMALIZATION.md`. Its results are confined to Level 1, the effective causal-event description, and comparisons with standard GR; they make no claim about deriving Level 1 from the Level 0 atemporal UARS substrate.

---

## 1. Derivation and Identities for $n_{\mathrm{eff}} = c_0 / c_g$

### 1.1. Initial Quantities and Status
Suppose we are given:
* a baseline / reference speed $c_0 > 0$;
* an effective signal propagation speed $c_g > 0$, depending on causal conditions $\Phi$ (and, where needed, on position or the chosen coordinate system).

In accordance with `DEF-02.2`, the effective propagation parameter / index is defined as:
$$n_{\mathrm{eff}} \equiv \frac{c_0}{c_g}.$$

This is a **definition / parameterization** (`[Definition]`), not an independent theorem that by itself proves the identity of gravity with an optical medium.

### 1.2. Algebraic Consequences of the Definition
Assuming $c_g > 0$ and finite $n_{\mathrm{eff}} > 0$, we directly obtain:
1. Expression of the effective propagation speed in terms of $n_{\mathrm{eff}}$:
   $$c_g = \frac{c_0}{n_{\mathrm{eff}}}.$$
2. Ratio for two different regions or states of causal conditions with parameters $c_{g,1}$, $c_{g,2}$ and corresponding $n_{\mathrm{eff},1} = c_0 / c_{g,1}$, $n_{\mathrm{eff},2} = c_0 / c_{g,2}$:
   $$\frac{n_{\mathrm{eff},2}}{n_{\mathrm{eff},1}} = \frac{c_{g,1}}{c_{g,2}}.$$

### 1.3. Signal Propagation Time and Fermat's Principle
Let the parameterized path element in the chosen coordinate system along a trajectory $\gamma$ be $\mathrm{d}l$, and let the local-effective propagation speed along this path be $c_g(x)$. Then the elementary signal transit time is:
$$\mathrm{d}T = \frac{\mathrm{d}l}{c_g(x)}.$$

Substituting $c_g(x) = \frac{c_0}{n_{\mathrm{eff}}(x)}$, we have:
$$\mathrm{d}T = \frac{n_{\mathrm{eff}}(x)}{c_0}\,\mathrm{d}l.$$

Integrating along the path $\gamma$, we obtain the propagation time functional (`PROP-02.2`):
$$T[\gamma] = \int_{\gamma} \frac{\mathrm{d}l}{c_g(x)} = \frac{1}{c_0} \int_{\gamma} n_{\mathrm{eff}}(x)\,\mathrm{d}l.$$

By the principle of least time (Fermat's principle), an extremal trajectory satisfies the variational condition:
$$\delta T[\gamma] = \frac{1}{c_0}\,\delta \int_{\gamma} n_{\mathrm{eff}}(x)\,\mathrm{d}l = 0.$$

In three-dimensional spatial ray parameterization with unit tangent $\hat{\mathbf{t}} = \mathrm{d}\mathbf{r}/\mathrm{d}l$, varying the optical path length yields the ray bending equation:
$$\frac{\mathrm{d}}{\mathrm{d}l}\left(n_{\mathrm{eff}}\,\frac{\mathrm{d}\mathbf{r}}{\mathrm{d}l}\right) = \nabla_{\perp} n_{\mathrm{eff}},$$
where $\nabla_{\perp}$ denotes the component of the spatial gradient perpendicular to $\hat{\mathbf{t}}$. If $n_{\mathrm{eff}}(x)$ varies in space (for instance, increases in the direction $\nabla_{\perp} n_{\mathrm{eff}} \neq 0$, corresponding to a decrease in $c_g(x)$), the signal trajectory bends toward higher $n_{\mathrm{eff}}$ (lower $c_g$).

---

## 2. Transition to the Effective Interval and Effective Metric $g_{\mathrm{eff}}$

### 2.1. Construction of the Effective Interval
In spacetime coordinates $x^{\mu} = (x^0, x^i)$, where $x^0 = c_0 t$ (or coordinate time $t$), matching lightlike / limiting signal propagation to the conditions $(\mathcal{E}, \prec, \Phi)$ is given by the effective interval (`DEF-02.3`):
$$\mathrm{d}s_{\mathrm{eff}}^2 = g_{\mathrm{eff}}(\Phi, c_g)_{\mu\nu}\,\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}.$$

For a limiting causal signal, the condition $\mathrm{d}s_{\mathrm{eff}}^2 = 0$ defines the local causal boundary (the light cone of the effective geometry).

### 2.2. Verification of Coordinate Consistency (`AX-02.1`)
Under a change of coordinates $\tilde{x}^{\alpha} = \tilde{x}^{\alpha}(x)$ with Jacobian $J^{\mu}_{\ \alpha} = \frac{\partial x^{\mu}}{\partial \tilde{x}^{\alpha}}$, we have:
$$\mathrm{d}x^{\mu} = \frac{\partial x^{\mu}}{\partial \tilde{x}^{\alpha}}\,\mathrm{d}\tilde{x}^{\alpha}.$$

Substituting into $\mathrm{d}s_{\mathrm{eff}}^2$, we obtain:
$$\mathrm{d}s_{\mathrm{eff}}^2 = g_{\mathrm{eff}}(\mu\nu)\,\frac{\partial x^{\mu}}{\partial \tilde{x}^{\alpha}}\frac{\partial x^{\nu}}{\partial \tilde{x}^{\beta}}\,\mathrm{d}\tilde{x}^{\alpha}\mathrm{d}\tilde{x}^{\beta} = \tilde{g}_{\mathrm{eff}}(\alpha\beta)\,\mathrm{d}\tilde{x}^{\alpha}\mathrm{d}\tilde{x}^{\beta},$$
where
$$\tilde{g}_{\mathrm{eff}}(\alpha\beta) = \frac{\partial x^{\mu}}{\partial \tilde{x}^{\alpha}} \frac{\partial x^{\nu}}{\partial \tilde{x}^{\beta}} g_{\mathrm{eff}}(\mu\nu).$$

This ensures that while coordinate speed or a scalar $n_{\mathrm{eff}}$ in a specific coordinate chart depends on the choice of coordinates, the effective metric $g_{\mathrm{eff}}$ itself transforms covariantly, and the causal order $e_1 \prec e_2$ (`AX-01.2`) remains invariant.

---

## 3. Limiting Cases and Checks

### 3.1. Homogeneous Limiting Case and SR (`PROP-03.1`)
In the limit of homogeneous propagation conditions ($\Phi = \text{const}$), when $c_g = c_0$ (that is, $n_{\mathrm{eff}} = 1$) and $g_{\mathrm{eff}}(\mu\nu) = \eta_{\mu\nu}$ in inertial coordinates:
* causal boundaries $\mathrm{d}s_{\mathrm{eff}}^2 = 0$ reduce to standard Minkowski light cones;
* if two events satisfy $e_1 \prec e_2$, the existence of a causally connected path between them is independent of the inertial frame;
* for spacelike-separated events, different observers can obtain different coordinate moments of simultaneity, which agrees with the relativity of simultaneity in SR without conflating it with causality.

### 3.2. Local Equivalence (`PROP-03.2`)
In a small local region where gradients of propagation conditions and tidal effects can be neglected, the local causal and kinematic picture for an observer in an accelerated frame or in a uniform gravitational field is indistinguishable in local measurements. Global distinguishability arises when considering broader regions (due to inhomogeneity of conditions $\Phi$ or the presence of field sources).

### 3.3. Light Rays, Weak Fields, and Standard Gravity Tests (`PROP-03.3`, `BENCH-03.3`, `LIM-02.1`, `LIM-03.1`, `LIM-03.2`, `LIM-04.1`)

#### 3.3.1. Ray Parameterization vs. Isotropic Weak-Field Metric
In the weak-field regime around a localized source of mass $M$ with Newtonian potential $\Phi_{\mathrm{N}}(r) = -GM/r$ ($|\Phi_{\mathrm{N}}| \ll c_0^2$) and impact parameter $b \gg r_s = 2GM/c_0^2$, two levels of description are contrasted:

1. **Ray / refractive parameterization (`PROP-02.2`, `PROP-03.3`):** setting $\mathrm{d}s_{\mathrm{eff}}^2 = 0$ along a spatial path with effective index $n_{\mathrm{eff}}(x) = c_0 / c_g(x)$ gives the variational law $\delta \int_{\gamma} n_{\mathrm{eff}}(x)\,\mathrm{d}l = 0$ and the transverse bending relation
   $$\frac{\mathrm{d}}{\mathrm{d}l}\left(n_{\mathrm{eff}}\,\frac{\mathrm{d}\mathbf{r}}{\mathrm{d}l}\right) = \nabla_{\perp} n_{\mathrm{eff}}.$$
2. **Isotropic effective metric (`BENCH-03.3`):** in isotropic weak-field coordinates, an effective metric with spatial parameter $\gamma_{\mathrm{eff}}$ is written as
   $$\mathrm{d}s_{\mathrm{eff}}^2 \approx -\left(1 + \frac{2\Phi_{\mathrm{N}}}{c_0^2}\right)c_0^2\,\mathrm{d}t^2 + \left(1 - \frac{2\gamma_{\mathrm{eff}}\Phi_{\mathrm{N}}}{c_0^2}\right)\mathrm{d}\mathbf{x}^2.$$

For null rays ($\mathrm{d}s_{\mathrm{eff}}^2 = 0$) in this weak-field metric, the coordinate light speed along the path satisfies
$$\frac{\mathrm{d}l}{\mathrm{d}t} \approx c_0 \sqrt{\frac{1 + \frac{2\Phi_{\mathrm{N}}}{c_0^2}}{1 - \frac{2\gamma_{\mathrm{eff}}\Phi_{\mathrm{N}}}{c_0^2}}} \approx c_0\left[1 + (1 + \gamma_{\mathrm{eff}})\frac{\Phi_{\mathrm{N}}}{c_0^2}\right].$$

#### 3.3.2. Weak-Field Benchmarks (`BENCH-03.3`)
1. **Light deflection:** integrating the transverse deflection across the weak-field encounter yields
   $$\Delta \theta_{\mathrm{eff}} \approx \frac{2(1 + \gamma_{\mathrm{eff}})\,GM}{c_0^2 b}.$$
   Reproducing the standard GR weak-field deflection $\Delta \theta_{\mathrm{GR}} \approx \frac{4GM}{c_0^2 b}$ requires $\gamma_{\mathrm{eff}} = 1$. A purely temporal-only shift ($\gamma_{\mathrm{eff}} = 0$) produces only $\frac{2GM}{c_0^2 b}$, highlighting the role of spatial metric components.
   In the current specification, $\gamma_{\mathrm{eff}}$ remains a free parameter: choosing $\gamma_{\mathrm{eff}}=1$ calibrates this benchmark to GR and is not derived from a dynamics law in `AX-04.1` (`LIM-03.2`).
2. **Signal time delay:** along a causal signal path passing near a gravitating concentration, the modified coordinate travel time relative to an unperturbed reference produces a positive delay $\Delta t_{\mathrm{signal}} = t_{\mathrm{eff}} - t_{\mathrm{ref}} > 0$ matching weak-field delay scaling.
3. **Gravitational redshift:** for causally ordered emission and reception events $e_{\mathrm{em}} \prec e_{\mathrm{rec}}$ across a weak-field potential difference, the first-order relative shift satisfies $\Delta \nu / \nu \approx \Delta \Phi_{\mathrm{N}} / c_0^2$.
4. **Free-fall motion:** in the non-relativistic weak-field limit, timelike/causal trajectories of test particles reduce to $\ddot{\mathbf{x}} \approx -\nabla \Phi_{\mathrm{N}}$.

#### 3.3.3. Explicit Anti-Conflation Checks and Limits (`LIM-02.1`, `LIM-03.1`, `LIM-04.1`)
* **Speed vs. index vs. medium:** $n_{\mathrm{eff}} = c_0 / c_g$ is a parameterization; it does not by itself turn empty space into a material medium or prove full tensorial equivalence with GR.
* **Weak-field agreement vs. full theory:** matching weak-field deflection, delay, redshift, and Newtonian free fall is a necessary benchmark (`FALS-02`), not a complete proof of GR equivalence in strong fields or full dynamical tensor regimes (`LIM-03.1`, `FALS-04`).
* **Causality vs. arrival time:** path-dependent travel time differences do not reverse causal order ($e_1 \prec e_2$) along causally connected events.
