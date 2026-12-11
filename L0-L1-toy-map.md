# Minimal L0→L1 Interface Toy Model

**Status:** Explicit mathematical toy model; not a derivation of physical spacetime.

This note gives UARS one concrete L0 structure and one partial map into L1. It makes the assumptions visible and identifies what remains unexplained.

## 1. L0 structure

Let
\[
\mathcal C_0=(X,\prec_0,\nu)
\]
where:

- $X$ is a countable set of abstract elements;
- $\prec_0$ is an irreflexive, transitive relation with no cycles;
- the open interval $\{z\in X:x\prec_0 z\prec_0 y\}$ is finite for every comparable pair $x\prec_0 y$ (local finiteness);
- $\nu(A)=|A|$ is the counting measure on finite subsets.

The elements have no coordinates, physical units, clock readings, or spacetime interpretation at L0. The relation $\prec_0$ is a formal structural order; it is not, by definition, physical succession or causal influence. The model is atemporal in this restricted sense: no duration or evolution parameter is included.

## 2. Conditional L0→L1 map

Restrict to the subset of structures for which a **faithful continuum-limit hypothesis** holds: at scales much larger than a discreteness scale $\ell$, there exists a connected, globally hyperbolic four-dimensional Lorentzian manifold $(M,g)$ and a coarse-graining map $\iota:X\to M$ such that:

1. the coarse-grained order agrees with the manifold causal order, within a specified resolution error;
2. for coarse regions $A$, $\ell^4\nu(A)$ converges to the spacetime volume $\int_{\iota(A)}dV_g$ as the continuum limit is taken.

Define the partial interface map
\[
\mathcal F_\ell(\mathcal C_0)=(\mathcal E,\prec_1,\mu_1),\qquad
\mathcal E=X,\quad \prec_1=\prec_0,\quad \mu_1=\ell^4\nu.
\]
The output is interpreted at L1 as an event set, causal order, and volume measure. In the continuum regime, causal order determines the conformal class $[g]$ under the reconstruction assumptions stated in `FORMALIZATION.md`; volume fixes the conformal factor because $dV_{\Omega^2g}=\Omega^4dV_g$ in four dimensions. The resulting $g_{\mathrm{eff}}$ then defines ideal-clock proper times by
\[
\tau[\gamma]=\frac1c\int_\gamma\sqrt{-g_{\mu\nu}dx^\mu dx^\nu}
\]
for timelike paths, provided clocks couple universally to this metric. That clock-coupling rule is an additional L1 matter assumption, not an output of $\mathcal F_\ell$.

## 3. Worked discrete instance: a Minkowski-cone poset

For one fully explicit mathematical instance, take $X=\mathbb Z^4$. Write an element as $n=(n^0,n^1,n^2,n^3)$ and define
$$n\prec_0 m\quad\Longleftrightarrow\quad \Delta n^0>0\quad\text{and}\quad (\Delta n^0)^2\geq(\Delta n^1)^2+(\Delta n^2)^2+(\Delta n^3)^2,$$
where $\Delta n^\mu=m^\mu-n^\mu$. This is a strict, transitive, locally finite relation; use counting measure $\nu$. For a scale $\ell>0$, define
$$\iota_\ell(n)=\ell(n^0,n^1,n^2,n^3)\in\mathbb R^{1,3},\qquad g=\mathrm{diag}(-1,1,1,1),$$
and the explicit sampled map
$$\mathcal F_\ell(\mathbb Z^4,\prec_0,\nu)=\left(\iota_\ell(X),\;\prec_{\eta}|_{\iota_\ell(X)},\;\ell^4\iota_{\ell*}\nu\right).$$
The discrete relation is exactly the restriction of Minkowski causal order to the lattice points. On regular bounded regions, the scaled counting measure converges to Minkowski volume as $\ell\to0$; the continuum L1 target is $(\mathbb R^{1,3},\eta)$.

This instance supplies a concrete map, but it also exposes its cost: the L0 relation already contains an oriented cone and the choice of four integer labels. Those labels have no physical time or spacetime meaning by stipulation, yet their pattern was selected to encode the Minkowski target. Therefore this is a sanity-check representation, **not** a derivation of causal structure, dimension, or spacetime from an otherwise unspecified atemporal substrate.

## 4. What the map does and does not establish

The map is explicit on its stated domain, but it is conditional and partial:

- $\prec_0$ is already an order relation. The map reinterprets a formal order as effective causal order; it does not derive why physical events have that order.
- The faithful continuum-limit hypothesis selects manifoldlike structures. The model does not prove that generic locally finite orders have a continuum limit or select four dimensions.
- Counting measure fixes metric scale only after the continuum correspondence and discreteness scale are assumed.
- No matter fields, Brans–Dicke action, value of $\omega_{\mathrm{BD}}$, or gravitational field equation follows from this map.

Thus this toy model demonstrates a possible order-plus-volume interface for L0→L1. It does not establish that UARS is physically realized, derive the Brans–Dicke baseline, or produce a new prediction. The continuum-limit hypothesis, clock coupling, and dynamics remain separate research obligations.

## 5. Minimal checks for a future implementation

A concrete finite or stochastic implementation should report:

1. the exact rule generating $(X,\prec_0)$ and $\nu$;
2. a test for local finiteness and absence of cycles;
3. continuum-approximation diagnostics, including dimension and curvature recovery;
4. how $\ell$ and the volume normalization are fixed;
5. a clock model and matter-coupling rule;
6. quantitative deviations from the continuum metric predictions at finite $\ell$.

Until these are supplied, the map is a formal interface example, not a completed emergence theory.
