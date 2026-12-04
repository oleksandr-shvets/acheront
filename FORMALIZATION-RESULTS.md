# Supplement to Formalization: Derivations and Limiting Cases

**Main Specification:** [`FORMALIZATION.md`](FORMALIZATION.md)  
**Repository:** `https://github.com/oleksandr-shvets/uarst/`

This supplement collects step-by-step derivations, identities, and analyses of limiting regimes for the **UARS Relational Gravity** hypothesis in accordance with the statements in `FORMALIZATION.md`.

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

If $n_{\mathrm{eff}}(x)$ varies in space (for instance, increases in the direction $\nabla n_{\mathrm{eff}} \neq 0$, corresponding to a decrease in $c_g(x)$), the signal trajectory bends toward higher $n_{\mathrm{eff}}$ (lower $c_g$).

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

### 3.3. Weak Field and Limits of a Simple Optical Analogy (`PROP-03.3`, `LIM-02.1`, `LIM-04.1`)
In a weak field, the effective metric $g_{\mathrm{eff}}$ (or, in a restricted approximation, a spatially varying effective refractive index $n_{\mathrm{eff}}(x)$) allows describing light deflection via $\delta \int_{\gamma} n_{\mathrm{eff}}(x)\,\mathrm{d}l = 0$ and signal time delays.

At the same time, when moving to more general configurations:
* the scalar parameter $n_{\mathrm{eff}} = c_0 / c_g$ does not cover all components of the metric tensor and dynamical tensor degrees of freedom;
* therefore, a full check of the model requires consistency of the tensor structure of $g_{\mathrm{eff}}$, the dynamics `AX-04.1`–`AX-04.2`, and the falsifiability criteria `FALS-01`–`FALS-04`.
