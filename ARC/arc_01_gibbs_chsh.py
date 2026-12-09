"""
Gibbs-consistency toy model for bipartite CHSH correlations (ARC research note).

Model: lambda on S^2, A = sign(a.l), B = -sign(b.l),
       rho(l | a, b) ∝ exp(kappa * (a.l)(b.l)).
E(theta; kappa) = <sign(a.l) sign(b.l)>  (singlet-convention correlation is -E).

Requires: numpy. Runtime: ~1 minute.
Quadrature: midpoint rule in (alpha, phi); error ≈ 0.002-0.005 in S
(the integrand has a sign discontinuity).
"""
import numpy as np

NA, NP = 600, 1200
_al = (np.arange(NA) + .5) * np.pi / NA
_ph = (np.arange(NP) + .5) * 2 * np.pi / NP
_ca, _sa = np.cos(_al)[:, None], np.sin(_al)[:, None]
_cp = np.cos(_ph)[None, :]
_w = _sa * np.ones((1, NP))
DEG = np.pi / 180


def E(theta, kappa):
    """<sign(a.l) sign(b.l)> with a = z, b at angle theta from a."""
    x = np.sin(theta) * _sa * _ca * _cp + np.cos(theta) * _ca ** 2  # x = (a.l)(b.l)
    e = np.exp(kappa * x)
    s = np.where(x >= 0, 1.0, -1.0)
    return (s * e * _w).sum() / (e * _w).sum()


def chsh(alpha_deg, kappa):
    """Settings a=0, b=alpha, a'=2alpha, b'=-alpha  ->  S = 3E(alpha) - E(3alpha)."""
    a = alpha_deg * DEG
    return 3 * E(a, kappa) - E(3 * a, kappa)


def s_star(kappa, alphas=np.arange(30, 91, 1.0)):
    return max((chsh(a, kappa), a) for a in alphas)


def find_kappa_star(target=2 * np.sqrt(2), lo=0.5, hi=5.0, it=25):
    for _ in range(it):
        mid = (lo + hi) / 2
        if s_star(mid, [60.0])[0] < target:   # optimum sits at alpha = 60 (cusp, E(pi) = -1)
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


if __name__ == "__main__":
    print("Sanity: E(45,0) =", round(E(45 * DEG, 0), 4), "(exact 0.5);  S(45,0) =", round(chsh(45, 0), 4))
    print("Sanity: E(90,2) =", round(E(90 * DEG, 2), 4), "(NOT 0: sign flips are compensated by the exponent)")
    print("\nkappa  S*(kappa)  alpha*")
    for k in [0, 0.5, 1, 1.609, 2, 3, 5, 10]:
        s, a = s_star(k)
        print(f"{k:5}  {s:8.4f}  {a:5.1f}")
    ks = find_kappa_star()
    print("\nkappa* (S* = 2*sqrt(2)) =", round(ks, 4))
    print("\ntheta  model(singlet)  -cos(theta)  deviation")
    for t in [15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165]:
        m, q = -E(t * DEG, ks), -np.cos(t * DEG)
        print(f"{t:5}  {m:14.3f}  {q:11.3f}  {m - q:9.3f}")
