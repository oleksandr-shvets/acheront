"""
ARC-02: inverse design of the L0 admissibility weight (numpy + scipy).

Deterministic sign outcomes on an S^2 link: A = sign(a.l), B = -sign(b.l).
Constraints: no-signalling marginals P(A=+)=P(B=+)=1/2 and E_corr(theta)=cos(theta)
  <=> P(same-sign lunes) = cos^2(theta/2).
Minimal-TV solution: keep lambda uniform inside each of the 4 lunes cut by the
planes perpendicular to a and b, reweight the lune masses.
"""
import numpy as np
from scipy.optimize import minimize
import scipy

NA, NP = 160, 320
_al = (np.arange(NA) + .5) * np.pi / NA
_ph = (np.arange(NP) + .5) * 2 * np.pi / NP
AL, PH = np.meshgrid(_al, _ph, indexing="ij")
L = np.stack([np.sin(AL) * np.cos(PH), np.sin(AL) * np.sin(PH), np.cos(AL)], -1).reshape(-1, 3)
W = np.sin(AL).reshape(-1); W /= W.sum()


def vec(t, p=0.0):
    return np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])


def rho_lune(a, b):
    th = np.arccos(np.clip(a @ b, -1, 1))
    same = np.sign(L @ a) * np.sign(L @ b) > 0
    pu = W[same].sum()                      # uniform mass of same-sign lunes = 1 - th/pi
    t = np.cos(th / 2) ** 2                 # required P(same)
    # At theta=0 or pi one lune class has zero area; the uniform density is a
    # continuous, normalized endpoint extension and gives the required perfect
    # (anti)correlation because the zero-area class is absent.
    if pu < 1e-14 or 1 - pu < 1e-14:
        return W.copy()
    r = np.where(same, t / pu, (1 - t) / (1 - pu)) * W
    return r / r.sum()


def E(a, b):
    return (np.sign(L @ a) * np.sign(L @ b) * rho_lune(a, b)).sum()


def mu_needed(th):
    """Coupling of the sign-Gibbs form rho ∝ exp(mu * s) that gives P(same)=cos^2(th/2)."""
    return 0.5 * np.log((1 / np.tan(th / 2)) ** 2 * th / (np.pi - th))


if __name__ == "__main__":
    D = np.pi / 180
    print(f"numpy={np.__version__}, scipy={scipy.__version__}; midpoint grid={NA}x{NP}; TV convention=0.5*L1")
    a = vec(0)
    print("theta  E_model  cos  P(A=+)")
    for t in [20, 45, 90, 135, 160]:
        b = vec(t * D); r = rho_lune(a, b)
        print(t, round(E(a, b), 4), round(np.cos(t * D), 4), round(r[(L @ a) > 0].sum(), 4))
    A, A2, B, B2 = vec(0), vec(90 * D), vec(45 * D), vec(-45 * D)
    print("CHSH:", round(E(A, B) + E(A, B2) + E(A2, B) - E(A2, B2), 4))
    print("mu(theta):", {t: round(mu_needed(t * D), 3) for t in [10, 30, 60, 90, 120, 150, 170]})

    # Sweep the full angular domain, including the endpoint conventions.
    angles = np.linspace(0, np.pi, 181)
    errors = np.array([E(a, vec(t)) - np.cos(t) for t in angles])
    print(f"full-angle grid: 0..180 deg, step=1 deg; max |E-cos(theta)|={np.max(np.abs(errors)):.3e}")
    print("analytic law: q_same=cos^2(theta/2), E=2*q_same-1=cos(theta); c1=1, all other Legendre coefficients=0")
    # No-signalling marginals on the same sweep; B=-sign(b.l).
    max_marginal_error = 0.0
    for t in angles:
        b = vec(t); r = rho_lune(a, b)
        pa = r[(L @ a) > 0].sum()
        pb = r[(L @ b) < 0].sum()
        max_marginal_error = max(max_marginal_error, abs(pa-.5), abs(pb-.5))
    print(f"no-signalling grid: max marginal deviation from 1/2={max_marginal_error:.3e}")

    # Distinguish deviation from a fixed uniform prior from Hall's pairwise
    # measurement-dependence measure.
    tv_uniform = []
    for t in angles:
        r = rho_lune(a, vec(t))
        tv_uniform.append(0.5 * np.abs(r - W).sum())
    print(f"TV(rho_theta, uniform): max={max(tv_uniform):.6f} at {angles[np.argmax(tv_uniform)]*180/np.pi:.1f} deg")

    def negTV(p):
        v = [vec(p[2 * i], p[2 * i + 1]) for i in range(4)]
        return -0.5 * np.abs(rho_lune(v[0], v[1]) - rho_lune(v[2], v[3])).sum()
    rng = np.random.default_rng(0); best = 0
    for _ in range(25):
        r = minimize(negTV, rng.uniform(0, np.pi, 8), method="Nelder-Mead",
                     options={"maxiter": 1500, "xatol": 1e-4, "fatol": 1e-7})
        best = max(best, -r.fun)
    print(f"Hall sample quadrature estimate: M/2≈{best:.6f}; corresponding F≈{1-best:.6f} (25 fixed-seed Nelder-Mead restarts over four 3D setting directions)")
    print("Finite optimizer and quadrature result only; no certified bound or all-settings supremum is computed.")

    # Naive gauge-invariant spinor (Bargmann) weight: Re Tr[Pa Pb Pn] = (1 + a.b + (a+b).n)/4
    for k in [1.0, 4.0]:
        for bdeg in [30, 90, 150]:
            b = vec(bdeg * D)
            x = (1 + a @ b + (L @ (a + b))) / 4
            r = np.exp(k * x) * W; r /= r.sum()
            print(f"Bargmann weight kappa={k} b={bdeg}deg: P(A=+) = {r[(L @ a) > 0].sum():.4f}")
