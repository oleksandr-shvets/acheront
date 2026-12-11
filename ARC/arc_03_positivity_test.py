"""ARC-03: Gram-positivity test for the ARC-01/02 rotational correlators.

Use the raw sign correlator E=<sign(a.l) sign(b.l)> (the singlet convention
flips one party's output). Its perfect same-setting value is E(theta=0)=1.
For this symmetric, unbiased, perfect-correlation family, Tsirelson's vector
criterion and Schoenberg's theorem reduce quantum admissibility to PSD of
K(a,b)=E(a·b), equivalently nonnegative Legendre coefficients summing to 1.
Requires the pinned numpy/scipy versions in requirements.txt.
"""
import numpy as np
import scipy
from scipy.special import eval_legendre

NA, NP = 360, 720
def sphere_grid(na, np_):
    al = (np.arange(na) + .5) * np.pi / na
    ph = (np.arange(np_) + .5) * 2 * np.pi / np_
    ca, sa = np.cos(al)[:, None], np.sin(al)[:, None]
    cp = np.cos(ph)[None, :]
    return ca, sa, cp, sa * np.ones((1, np_))


_GRID = sphere_grid(NA, NP)


def E(theta, kappa, grid=_GRID):
    ca, sa, cp, w = grid
    x = np.sin(theta) * sa * ca * cp + np.cos(theta) * ca ** 2
    e = np.exp(kappa * x)
    return (np.where(x >= 0, 1.0, -1.0) * e * w).sum() / (e * w).sum()


_t, _wt = np.polynomial.legendre.leggauss(64)
_th = np.arccos(_t)


def legendre_coeffs(kappa, lmax=9, grid=_GRID):
    Ev = np.array([E(x, kappa, grid) for x in _th])
    return np.array([(2 * l + 1) / 2 * (_wt * Ev * eval_legendre(l, _t)).sum() for l in range(lmax + 1)])


def min_eig_witness(kappa, rng, sizes=(8, 12, 20), tries=200):
    tg = np.linspace(-1, 1, 201)
    Et = np.array([E(np.arccos(c), kappa) for c in tg])
    best = 0.0
    for N in sizes:
        for _ in range(tries):
            P = rng.normal(size=(N, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
            M = np.interp(np.clip(P @ P.T, -1, 1), tg, Et); np.fill_diagonal(M, 1.0)
            best = min(best, np.linalg.eigvalsh(M)[0])
    return best


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True)
    print(f"numpy={np.__version__}, scipy={scipy.__version__}; sphere grid={NA}x{NP}; Legendre quadrature=64 nodes")
    print("ARC-01 c2 estimates (quantum admissibility requires exact c2 >= 0; these quadrature signs are uncertified):")
    print("No rigorous quadrature error bound is computed; treat these as finite numerical evidence only.")
    ks = [0, 0.02, 0.05, 0.1, 0.25, 0.5, 1.0, 1.6088, 3.0]
    for k in ks:
        c = legendre_coeffs(k, 2)
        print(f"  kappa={k:5}: c2={c[2]:+.6f}; sum(c0..c2)={c.sum():.6f}")
    print("c2 quadrature convergence:")
    for k in [0.02, 0.5, 1.6088]:
        vals = []
        for na, np_ in [(180, 360), (360, 720), (720, 1440)]:
            vals.append(legendre_coeffs(k, 2, sphere_grid(na, np_))[2])
        print(f"  kappa={k}: 180x360 {vals[0]:+.6f}; 360x720 {vals[1]:+.6f}; 720x1440 {vals[2]:+.6f}")
    print("ARC-02 exact inverse law: E(theta)=cos(theta), c1=1, all other Legendre coefficients=0; K_ij=a_i·a_j is PSD for every finite setting set.")
    rng = np.random.default_rng(3)
    for k in [0.5, 1.609]:
        print(f"finite-setting witness kappa={k}: min eigenvalue = {min_eig_witness(k, rng):.3f}")
    t45, t135 = np.cos(np.pi / 4), np.cos(3 * np.pi / 4)
    v = sorted(((3 * eval_legendre(l, t45) - eval_legendre(l, t135), l) for l in range(1, 80)), reverse=True)
    print("CHSH of pure Legendre modes P_l (top 3, scanned l=1..79 only):", [(round(float(a), 4), l) for a, l in v[:3]])
