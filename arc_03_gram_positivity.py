"""
ARC-03: Gram-positivity (Tsirelson + Schoenberg) test of rotation-covariant correlators.

For unbiased marginals and E(0)=1, the correlator E(a.b) is quantum-realisable
iff the kernel K(a,b)=E(a.b) is positive semidefinite on S^2
iff all Legendre coefficients c_l >= 0 (Schoenberg). Requires numpy, scipy (~1 min).
Model tested: ARC-01 Gibbs family, rho(l|a,b) ∝ exp(kappa (a.l)(b.l)), E=<sign(a.l)sign(b.l)>.
"""
import numpy as np
from scipy.special import eval_legendre

NA, NP = 360, 720
_al = (np.arange(NA) + .5) * np.pi / NA
_ph = (np.arange(NP) + .5) * 2 * np.pi / NP
_ca, _sa = np.cos(_al)[:, None], np.sin(_al)[:, None]
_cp = np.cos(_ph)[None, :]
_w = _sa * np.ones((1, NP))


def E(theta, kappa):
    x = np.sin(theta) * _sa * _ca * _cp + np.cos(theta) * _ca ** 2
    e = np.exp(kappa * x)
    return (np.where(x >= 0, 1.0, -1.0) * e * _w).sum() / (e * _w).sum()


_t, _wt = np.polynomial.legendre.leggauss(64)
_th = np.arccos(_t)


def legendre_coeffs(kappa, lmax=9):
    Ev = np.array([E(x, kappa) for x in _th])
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
    print("c_2 onset (must be >= 0 for a quantum model):")
    for k in [0, 0.02, 0.05, 0.1, 0.25, 0.5, 1.0, 1.609, 3.0]:
        print(f"  kappa={k:5}: c_2 = {legendre_coeffs(k, 2)[2]:+.4f}")
    rng = np.random.default_rng(3)
    for k in [0.5, 1.609]:
        print(f"finite-setting witness kappa={k}: min eigenvalue = {min_eig_witness(k, rng):.3f}")
    t45, t135 = np.cos(np.pi / 4), np.cos(3 * np.pi / 4)
    v = sorted(((3 * eval_legendre(l, t45) - eval_legendre(l, t135), l) for l in range(1, 80)), reverse=True)
    print("CHSH of pure Legendre modes P_l (top 3):", [(round(float(a), 4), l) for a, l in v[:3]])
