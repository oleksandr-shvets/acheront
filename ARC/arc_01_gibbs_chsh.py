"""
Gibbs-consistency toy model for bipartite CHSH correlations (ARC research note).

Model: lambda on S^2, A = sign(a.l), B = -sign(b.l),
       rho(l | a, b) ∝ exp(kappa * (a.l)(b.l)).
E(theta; kappa) = <sign(a.l) sign(b.l)>  (singlet-convention correlation is -E).

Requires: numpy. Runtime: ~1 minute.
Quadrature: midpoint rule in (alpha, phi), NA=600, NP=1200. The script
prints the resolution, tuned kappa, a 1-degree full-angle residual scan,
no-signalling marginals, and measurement-dependence costs. The latter is
reported only for the displayed CHSH setting pairs and is a lower bound on
Hall's all-settings supremum. Quadrature has a sign-discontinuity error;
repeat at larger NA, NP before treating digits as converged.
"""
import numpy as np

NA, NP = 600, 1200
_al = (np.arange(NA) + .5) * np.pi / NA
_ph = (np.arange(NP) + .5) * 2 * np.pi / NP
_ca, _sa = np.cos(_al)[:, None], np.sin(_al)[:, None]
_cp = np.cos(_ph)[None, :]
_w = _sa * np.ones((1, NP))
_Lx = _sa * _cp
_Ly = _sa * np.sin(_ph)[None, :]
_Lz = _ca * np.ones((1, NP))
_W = _w / _w.sum()
DEG = np.pi / 180


def unit(deg):
    t = deg * DEG
    return np.array([np.cos(t), np.sin(t), 0.0])


def rho_grid(a, b, kappa):
    """Density relative to uniform sphere measure, normalized on the grid."""
    dots_a = a[0] * _Lx + a[1] * _Ly + a[2] * _Lz
    dots_b = b[0] * _Lx + b[1] * _Ly + b[2] * _Lz
    e = np.exp(kappa * dots_a * dots_b)
    return e / (e * _W).sum()


def E(theta, kappa):
    """Raw sign correlator <sign(a.l) sign(b.l)>; singlet correlation is -E."""
    if kappa == 0:
        principal = np.arccos(np.clip(np.cos(theta), -1.0, 1.0))
        return 1.0 - 2.0 * principal / np.pi
    a = np.array([0.0, 0.0, 1.0])
    b = np.array([np.sin(theta), 0.0, np.cos(theta)])
    r = rho_grid(a, b, kappa)
    x = (a[0] * _Lx + a[1] * _Ly + a[2] * _Lz) * (b[0] * _Lx + b[1] * _Ly + b[2] * _Lz)
    return (np.where(x >= 0, 1.0, -1.0) * r * _W).sum()


def marginal_plus(a, b, kappa, side):
    r = rho_grid(a, b, kappa)
    v = a if side == "A" else b
    dot = v[0] * _Lx + v[1] * _Ly + v[2] * _Lz
    outcome_plus = dot > 0 if side == "A" else dot < 0
    return (r * _W * outcome_plus).sum()


def tv(r1, r2):
    """Total variation = 1/2 L1 distance between normalized densities."""
    return 0.5 * (np.abs(r1 - r2) * _W).sum()


def chsh(alpha_deg, kappa):
    """Settings a=0, b=alpha, a'=2alpha, b'=-alpha  ->  S = 3E(alpha) - E(3alpha)."""
    a = alpha_deg * DEG
    return 3 * E(a, kappa) - E(3 * a, kappa)


def s_sym_grid(kappa, alphas=np.arange(30, 91, 1.0)):
    """Grid maximum in the displayed symmetric coplanar CHSH family only."""
    return max((chsh(a, kappa), a) for a in alphas)


def find_kappa_star(target=2 * np.sqrt(2), lo=0.5, hi=5.0, it=25):
    for _ in range(it):
        mid = (lo + hi) / 2
        if s_sym_grid(mid, [60.0])[0] < target:   # solve the alpha=60 symmetric CHSH value
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


if __name__ == "__main__":
    print(f"numpy={np.__version__}; grid: NA={NA}, NP={NP}; raw E=<sign(a.l)sign(b.l)>; singlet C=-E")
    print("Sanity: E(45,0) =", round(E(45 * DEG, 0), 4), "(exact 0.5);  S(45,0) =", round(chsh(45, 0), 4))
    print("Sanity: E(90,2) =", round(E(90 * DEG, 2), 4), "(NOT 0: sign flips are compensated by the exponent)")
    print("\nkappa  S_sym-grid  alpha_grid_max")
    for k in [0, 0.5, 1, 1.609, 2, 3, 5, 10]:
        s, a = s_sym_grid(k)
        print(f"{k:5}  {s:8.4f}  {a:5.1f}")
    ks = find_kappa_star()
    print("\nkappa* (S_sym(alpha=60 deg) = 2*sqrt(2)) =", round(ks, 4))
    angles = np.arange(0.0, 181.0, 1.0)
    residuals = np.array([E(t * DEG, ks) - np.cos(t * DEG) for t in angles])
    print("full-angle scan: theta=0..180 deg, step=1 deg")
    print(f"max |E-cos(theta)|={np.max(np.abs(residuals)):.6f} at {angles[np.argmax(np.abs(residuals))]:.0f} deg; RMS={np.sqrt(np.mean(residuals**2)):.6f}")
    print("theta_deg,E_raw,target_cos,residual")
    for t in range(0, 181, 15):
        d = E(t * DEG, ks) - np.cos(t * DEG)
        print(f"{t},{E(t * DEG, ks):.6f},{np.cos(t * DEG):.6f},{d:+.6f}")

    # Hall's convention: M = sup ||rho_xy-rho_x'y'||_1 and F=1-M/2.
    # TV is half this L1 distance. The four CHSH pairs only give a lower bound
    # on the all-settings supremum, hence an upper bound on global F.
    settings = {"a0": unit(0), "a1": unit(120), "b0": unit(60), "b1": unit(-60)}
    pairs = [("a0", "b0"), ("a0", "b1"), ("a1", "b0"), ("a1", "b1")]
    rhos = [rho_grid(settings[a], settings[b], ks) for a, b in pairs]
    tv_pair = max(tv(rhos[i], rhos[j]) for i in range(4) for j in range(i))
    tv_uniform = [tv(r, np.ones_like(r)) for r in rhos]
    print(f"four CHSH-pair TV quadrature estimate={tv_pair:.6f}; sampled Hall M/2 estimate≈{tv_pair:.6f}; sampled F estimate≈{1-tv_pair:.6f}")
    print("These are uncertified finite-setting/quadrature estimates, not rigorous bounds or an all-settings cost.")
    print(f"TV from uniform over four CHSH pairs: min={min(tv_uniform):.6f}, max={max(tv_uniform):.6f}")
    print("No-signalling grid check at kappa*: max marginal deviations from 1/2 =", end=" ")
    ps = [marginal_plus(settings[a], settings[b], ks, side)
          for a, b in pairs for side in ("A", "B")]
    print(f"{max(abs(p-.5) for p in ps):.3e}")
