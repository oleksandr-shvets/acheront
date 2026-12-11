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

For a static, isotropic scalar-index model, parameterize the ray by Euclidean arclength $l$ and set $\hat{\mathbf{t}}=\mathrm{d}\mathbf{r}/\mathrm{d}l$. The Euler–Lagrange equation for $\int n_{\mathrm{eff}}(\mathbf r)\,dl$ is
$$\frac{\mathrm{d}}{\mathrm{d}l}\left(n_{\mathrm{eff}}\hat{\mathbf{t}}\right)=\nabla n_{\mathrm{eff}}.$$
Taking its component perpendicular to the ray gives the equivalent bending equation
$$n_{\mathrm{eff}}\frac{\mathrm{d}\hat{\mathbf{t}}}{\mathrm{d}l}=\nabla_{\perp} n_{\mathrm{eff}},\qquad \text{or}\qquad \frac{\mathrm{d}\hat{\mathbf{t}}}{\mathrm{d}l}=\nabla_{\perp}\ln n_{\mathrm{eff}}.$$
The longitudinal component of the full Euler–Lagrange equation is the identity $dn_{\mathrm{eff}}/dl=\hat{\mathbf{t}}\cdot\nabla n_{\mathrm{eff}}$. Rays bend toward higher $n_{\mathrm{eff}}$ (lower $c_g$) when the transverse gradient is nonzero. These scalar equations assume the fixed spatial reference metric stated in `PROP-02.2`; a general curved or stationary metric requires its corresponding optical metric / functional.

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

### 3.2. Local Equivalence Reference (`GR-03.2`)
In a small local region where tidal effects can be neglected, GR's local-equivalence result makes a uniform gravitational field and uniform acceleration indistinguishable by local measurements. The selected BD model's universal Jordan-metric coupling gives the corresponding test-body premise. This is a known reference property of metric theories, not a derivation from UARS Level 0.

### 3.3. GR Reference Results and Weak-Field Benchmarks (`PROP-03.3`, `BENCH-03.3`, `LIM-02.1`, `LIM-03.1`, `LIM-03.2`, `LIM-04.1`)

#### 3.3.1. Ray Parameterization vs. Isotropic Weak-Field Metric
In the weak-field regime around a localized source of mass $M$ with Newtonian potential $\Phi_{\mathrm{N}}(r) = -GM/r$ ($|\Phi_{\mathrm{N}}| \ll c_0^2$) and impact parameter $b \gg r_s = 2GM/c_0^2$, two levels of description are contrasted:

1. **Ray / refractive parameterization (`PROP-02.2`, `PROP-03.3`):** setting $\mathrm{d}s_{\mathrm{eff}}^2 = 0$ along a spatial path with effective index $n_{\mathrm{eff}}(x) = c_0 / c_g(x)$ gives the variational law $\delta \int_{\gamma} n_{\mathrm{eff}}(x)\,\mathrm{d}l = 0$ and the transverse bending relation
   $$\frac{\mathrm{d}}{\mathrm{d}l}\left(n_{\mathrm{eff}}\,\frac{\mathrm{d}\mathbf{r}}{\mathrm{d}l}\right) = \nabla_{\perp} n_{\mathrm{eff}}.$$
2. **Isotropic effective metric (`BENCH-03.3`):** in isotropic weak-field coordinates, an effective metric with spatial parameter $\gamma_{\mathrm{eff}}$ is written as
   $$\mathrm{d}s_{\mathrm{eff}}^2 \approx -\left(1 + \frac{2\Phi_{\mathrm{N}}}{c_0^2}\right)c_0^2\,\mathrm{d}t^2 + \left(1 - \frac{2\gamma_{\mathrm{eff}}\Phi_{\mathrm{N}}}{c_0^2}\right)\mathrm{d}\mathbf{x}^2.$$

For null rays ($\mathrm{d}s_{\mathrm{eff}}^2 = 0$) in this weak-field metric, the coordinate light speed along the path satisfies
$$\frac{\mathrm{d}l}{\mathrm{d}t} \approx c_0 \sqrt{\frac{1 + \frac{2\Phi_{\mathrm{N}}}{c_0^2}}{1 - \frac{2\gamma_{\mathrm{eff}}\Phi_{\mathrm{N}}}{c_0^2}}} \approx c_0\left[1 + (1 + \gamma_{\mathrm{eff}})\frac{\Phi_{\mathrm{N}}}{c_0^2}\right].$$

#### 3.3.2. PPN Formula and GR Reference (`GR-03.1`, `BENCH-03.3`)

The following light-deflection formula is obtained from the parameterized weak-field metric above; it is not a field-equation derivation for URG. General Relativity supplies the comparison value $\gamma=1$:

1. **Light deflection:** integrating the transverse deflection across the weak-field encounter yields
   $$\Delta \theta_{\mathrm{eff}} \approx \frac{2(1 + \gamma_{\mathrm{eff}})\,GM}{c_0^2 b}.$$
   The GR value $\Delta \theta_{\mathrm{GR}} \approx 4GM/(c_0^2b)$ follows when $\gamma_{\mathrm{eff}}=1$. A purely temporal-only shift ($\gamma_{\mathrm{eff}}=0$) gives half that value. In the phenomenological metric, setting $\gamma_{\mathrm{eff}}=1$ is calibration, not an URG derivation (`LIM-03.2`). The Brans–Dicke equations instead predict a conditional $\gamma_{\mathrm{PPN}}(\omega_{\mathrm{BD}})$ in §4.

#### 3.3.3. Benchmark Targets, Not Derived URG Results (`BENCH-03.3`)

The remaining entries in `BENCH-03.3` state what a concrete model must calculate and compare. The general statements below are GR/Newtonian reference targets; they do not follow from causal order, the optical analogy, or the benchmark definition alone:

* **Signal time delay:** the Brans–Dicke Shapiro delay is calculated in §4.3 below.
* **Gravitational redshift:** calculate clock-frequency ratios from the model metric. For a stationary GR spacetime, the reference is the ratio of lapse factors; the weak-field potential formula is a target. A separate calculation for the BD model appears in §4.3.
* **Free fall and orbits:** derive the motion law from the model's matter coupling and compare it with the Newtonian weak-field acceleration. The test-body geodesic and periapsis results for BD are given in §4.4; these are model-specific calculations, not consequences of the UARS axioms alone.

#### 3.3.4. Explicit Anti-Conflation Checks and Limits (`LIM-02.1`, `LIM-03.1`, `LIM-04.1`)
* **Speed vs. index vs. medium:** $n_{\mathrm{eff}} = c_0 / c_g$ is a parameterization; it does not by itself turn empty space into a material medium or prove full tensorial equivalence with GR.
* **Reference result vs. model output:** the GR values are comparison targets; agreement must be shown by solving or approximating a specific model. The selected BD model's outputs are stated separately in §4.
* **Weak-field agreement vs. full theory:** matching weak-field deflection, delay, redshift, and Newtonian free fall is a necessary benchmark (`FALS-02`), not a complete proof of GR equivalence in strong fields or full dynamical tensor regimes (`LIM-03.1`, `FALS-04`).
* **Causality vs. arrival time:** path-dependent travel time differences do not reverse causal order ($e_1 \prec e_2$) along causally connected events.

## 4. Concrete L1 Baseline: Massless Jordan-Frame Brans–Dicke

This section evaluates the specific model declared by `MODEL-04.1` in `FORMALIZATION.md`. It is a standard scalar–tensor model chosen to make the L1 gravitational dynamics explicit. It is not derived from UARS Level 0 and does not implement a varying locally measured speed of light.

### 4.1. Action and Field Equations (`MODEL-04.1`, `EQ-04.1`)

Take signature $(-,+,+,+)$, set $c=1$ in the action, use a positive scalar $\phi$, constant $\omega_{\mathrm{BD}}>-3/2$, and set the scalar potential to zero. Assume asymptotic flatness with $\phi\to\phi_0>0$; the action is written up to the boundary term appropriate to the chosen variational boundary conditions:
$$S=\frac{1}{16\pi}\int \mathrm{d}^4x\sqrt{-g}\left(\phi R-\frac{\omega_{\mathrm{BD}}}{\phi}\nabla_\mu\phi\nabla^\mu\phi\right)+S_{\mathrm m}[g_{\mu\nu},\psi].$$
Matter is universally and minimally coupled to the Jordan metric $g_{\mu\nu}$. Varying with respect to $g^{\mu\nu}$ and $\phi$ gives
$$G_{\mu\nu}=\frac{8\pi}{\phi}T_{\mu\nu}+\frac{\omega_{\mathrm{BD}}}{\phi^2}\left(\nabla_\mu\phi\nabla_\nu\phi-\frac12 g_{\mu\nu}(\nabla\phi)^2\right)+\frac{1}{\phi}\left(\nabla_\mu\nabla_\nu\phi-g_{\mu\nu}\Box\phi\right),$$
$$\Box\phi=\frac{8\pi T}{2\omega_{\mathrm{BD}}+3},\qquad \nabla_\mu T^{\mu\nu}=0,$$
where $T_{\mu\nu}=-(2/\sqrt{-g})\delta S_{\mathrm m}/\delta g^{\mu\nu}$ and $T=g^{\mu\nu}T_{\mu\nu}$. The scalar equation follows by combining the direct scalar variation with the trace of the metric equation. The conservation law follows from diffeomorphism invariance of the matter action and its universal metric coupling.

### 4.2. PPN Predictions and Observational Calibration (`CAL-04.1`, `PRED-04.1`)

For the massless constant-coupling theory in the weak-field regime with asymptotic scalar value $\phi_0$, the standard PPN solution gives
$$\gamma_{\mathrm{PPN}}=\frac{\omega_{\mathrm{BD}}+1}{\omega_{\mathrm{BD}}+2},\qquad \beta_{\mathrm{PPN}}=1.$$
Thus $\gamma_{\mathrm{PPN}}-1=-1/(\omega_{\mathrm{BD}}+2)$; it is a model output conditional on the input coupling, not an independently selected PPN fit parameter. In units $c=1$, the Newton constant measured in a Cavendish experiment is $G_N=\phi_0^{-1}(2\omega_{\mathrm{BD}}+4)/(2\omega_{\mathrm{BD}}+3)$. The published Cassini measurement is $\gamma-1=(2.1\pm2.3)\times10^{-5}$, with the quoted uncertainty at $1\sigma$ ([Bertotti, Iess & Tortora 2003](https://www.nature.com/articles/nature01997)). A commonly used uncertainty-scale summary is $|\gamma-1|\lesssim2.3\times10^{-5}$; using that scale gives $\omega_{\mathrm{BD}}\gtrsim4.35\times10^4$. This is not a 95% confidence interval. The lower bound calibrates the allowed input parameter; the theory does not derive a unique $\omega_{\mathrm{BD}}$. It applies to massless constant-$\omega$ BD; adding a scalar mass or screening changes the inference. Separately, MESSENGER reported $\beta-1=(-1.6\pm1.8)\times10^{-5}$ as a formal covariance uncertainty under a metric-theory parameterization; the GR value lies within the reported $1\sigma$ uncertainty, and the result depends on the fit and correlated parameters ([Genova et al. 2018](https://www.nature.com/articles/s41467-017-02558-1)). A 2025 summary quotes a looser $|\beta-1|\lesssim8\times10^{-5}$ scale without assigning it a confidence level ([de Mora Losada et al. 2025](https://www.aanda.org/articles/aa/pdf/2025/02/aa52814-24.pdf)).

In the weak-field isotropic metric, using the locally measured Newton constant $G_N$ and Newtonian potential $U=G_NM/r>0$,
$$g_{00}=-(1-2U/c^2)+O(c^{-4}),\qquad g_{ij}=(1+2\gamma_{\mathrm{PPN}}U/c^2)\delta_{ij}+O(c^{-4}).$$
Compared with the earlier sign convention $\Phi_N=-U$, this is the same weak-field form as `BENCH-03.3`. The PPN spatial-curvature parameter is therefore a prediction of the BD dynamics.

### 4.3. Shapiro Time Delay (`PRED-04.2`)

In the weak-field isotropic metric, let $U=G_NM/r>0$. Setting $ds^2=0$ gives
$$c\,dt\simeq\left[1+(1+\gamma_{\mathrm{PPN}})\frac{U}{c^2}\right]dl.$$
Subtracting the flat-space travel time and integrating along the unperturbed path between endpoints at radial distances $r_e$ and $r_r$, separated by Euclidean distance $R$, yields the one-way Shapiro delay
$$\Delta t_{\mathrm{BD}}=(1+\gamma_{\mathrm{PPN}})\frac{G_NM}{c^3}\ln\!\left(\frac{r_e+r_r+R}{r_e+r_r-R}\right).$$
The logarithmic approximation assumes a weak static field and a straight zeroth-order path; higher-order corrections are omitted. For massless Brans–Dicke,
$$1+\gamma_{\mathrm{PPN}}=\frac{2\omega_{\mathrm{BD}}+3}{\omega_{\mathrm{BD}}+2}=2-\frac{1}{\omega_{\mathrm{BD}}+2},\qquad \frac{\Delta t_{\mathrm{BD}}}{\Delta t_{\mathrm{GR}}}=\frac{1+\gamma_{\mathrm{PPN}}}{2}=1-\frac{1}{2(\omega_{\mathrm{BD}}+2)}.$$
Using the commonly quoted Cassini scale $|\gamma-1|\lesssim2.3\times10^{-5}$, the coefficient of the logarithm differs from GR by at most about $1.15\times10^{-5}$ (with the same endpoint geometry). This is the model's Shapiro-delay output; applying it to a specific tracking dataset also requires its two-way link geometry, solar-plasma model, and nuisance-parameter analysis. The weak-field delay formula and PPN dependence are standard [post-Newtonian results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5255900/), evaluated here for the selected BD parameterization.

As a transparent scale estimate, take nearly opposite solar-conjunction endpoints at $r_e=1\,\mathrm{AU}$ and $r_r=7.4\,\mathrm{AU}$ with impact parameter $b=1.6R_\odot$. Using $\ln[(r_e+r_r+R)/(r_e+r_r-R)]\simeq\ln(4r_er_r/b^2)=13.19$ gives a GR one-way delay of about $130\,\mu\mathrm{s}$ and round-trip delay of about $260\,\mu\mathrm{s}$. At the Cassini uncertainty-scale bound, the allowed BD-vs-GR coefficient difference corresponds to at most about $1.5\,\mathrm{ns}$ one-way (about $3.0\,\mathrm{ns}$ round-trip) for this idealized geometry. These are illustrative calculations, not a reanalysis of Cassini tracking data.

### 4.4. Gravitational Redshift (`PRED-04.2`)

In a stationary metric, a photon has conserved Killing energy $E=-p_t$. A static observer has four-velocity $u^t=1/\sqrt{-g_{00}}$ (with $x^0=ct$), so its locally measured photon frequency is proportional to $E/\sqrt{-g_{00}}$. Therefore
$$\frac{\nu_r}{\nu_e}=\sqrt{\frac{[-g_{00}(e)]}{[-g_{00}(r)]}}.$$
For a weak, static source with $\Phi_N=-G_NM/r$, the BD field equations give $g_{00}=-(1+2\Phi_N/c^2)+O(c^{-4})$ in the standard weak-field gauge. This becomes $\nu_r/\nu_e\simeq1+[\Phi_N(e)-\Phi_N(r)]/c^2$. Universal Jordan-frame matter coupling makes this metric the one measured by clocks and photons. A strong-field redshift requires solving the source and boundary-value problem, rather than extrapolating this weak-field expression.

### 4.5. Test-Body Orbits (`PRED-04.2`)

For a structureless test body, the matter action is $S_{\mathrm{pp}}=-mc\int\mathrm{d}s$ (restoring $c$), whose stationary paths are timelike geodesics of the Jordan metric. In the Newtonian limit this gives $\ddot{\mathbf{x}}=-\nabla\Phi_N$. At first post-Newtonian order, the standard periapsis advance for a weakly self-gravitating test body is
$$\Delta\varpi=\frac{2+2\gamma_{\mathrm{PPN}}-\beta_{\mathrm{PPN}}}{3}\frac{6\pi G_NM}{a(1-e^2)c^2}=\frac{1+2\gamma_{\mathrm{PPN}}}{3}\frac{6\pi G_NM}{a(1-e^2)c^2},$$
where $a$ and $e$ are the orbit's semi-major axis and eccentricity. The second equality uses $\beta_{\mathrm{PPN}}=1$. This is the GR value in the $\omega_{\mathrm{BD}}\to\infty$ limit, with a small finite-$\omega_{\mathrm{BD}}$ correction. Compact bodies can acquire scalar sensitivities, so this test-body PPN formula does not cover strong-field binary dynamics.

### 4.6. Gravitational-Wave Characteristics (`PRED-04.3`)

Linearizing the massless field equations about a regular vacuum background yields two tensor polarizations and one scalar radiative degree of freedom. The principal (highest-derivative) parts of the tensor and scalar wave equations have the Jordan-metric null cone as their characteristic cone, so their geometric-optics propagation speed is the local metric light speed $c$. The model can still differ from GR in polarization content and source generation, including scalar radiation. The multimessenger GW170817/GRB 170817A constraint on tensor-wave speed is consistent with this luminal prediction; it is not a bound on every possible scalar amplitude or emission channel. See the [Brans–Dicke wave-sector review](https://link.springer.com/article/10.1140/epjc/s10052-021-09123-7) and the [LIGO/Virgo multimessenger result](https://arxiv.org/abs/1710.05834).

### 4.7. Scalar-Sector Signature and Model Status (`PRED-04.3`, `LIM-04.3`)

The static scalar field gives a quantitative weak-field signature. For a weakly self-gravitating, nonrelativistic source, $T\simeq-\rho c^2$ and the scalar equation reduces to a Poisson equation. With $\phi\to\phi_0$ at infinity, the exterior solution to leading order is
$$\frac{\phi(r)-\phi_0}{\phi_0}\simeq\frac{1}{\omega_{\mathrm{BD}}+2}\frac{G_NM}{rc^2}=(1-\gamma_{\mathrm{PPN}})\frac{U(r)}{c^2}.$$
Equivalently, the dimensionless Einstein-frame scalar coupling satisfies $\alpha_0^2=1/(2\omega_{\mathrm{BD}}+3)$ and $1-\gamma=2\alpha_0^2/(1+\alpha_0^2)$. At the conventional Cassini-scale limit $\omega_{\mathrm{BD}}\gtrsim4.35\times10^4$, this gives $\alpha_0\lesssim3.4\times10^{-3}$ and, at the solar photosphere where $U_\odot/c^2\simeq2.12\times10^{-6}$, $|\phi-\phi_0|/\phi_0\lesssim4.9\times10^{-11}$. This is a scalar-field profile, not a detector strain. A waveform amplitude or dipole-radiation prediction requires compact-body sensitivities, source parameters, and a detector-response calculation; those are not supplied here.

### 4.8. Model-Specific Outputs and Their Status (`LIM-04.3`)

The equations yield the conditional PPN parameters, metric redshift, test-body geodesics, and luminal wave characteristics calculated above. The additional scalar degree of freedom allows scalar polarization/radiation; its quantitative amplitude for a source is not calculated here, so it is a candidate discriminator rather than a new, quantified URG prediction. These are known consequences of the selected Brans–Dicke model, not novel results of this research program. The model reproduces weak-field GR only within observational precision at large $\omega_{\mathrm{BD}}$. It leaves open the UARS Level-0-to-Level-1 emergence map and must not be described as a derivation of spacetime or of a varying physical local $c$.
