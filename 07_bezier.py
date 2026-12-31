"""La courbe de Bézier : quatre points, et toutes les lettres du monde."""
import numpy as np
def casteljau(P, t):
    P = [np.array(p, float) for p in P]
    while len(P) > 1: P = [(1-t)*a+t*b for a, b in zip(P, P[1:])]
    return P[0]
P = [(0, 0), (0, 100), (100, 100), (100, 0)]
for t in (0, .25, .5, 1): print(f"t = {t:4.2f} -> {casteljau(P, t)}")
def decoupe(P, t):
    P = [np.array(p, float) for p in P]; g, d = [P[0]], [P[-1]]
    while len(P) > 1:
        P = [(1-t)*a+t*b for a, b in zip(P, P[1:])]; g.append(P[0]); d.append(P[-1])
    return g, d[::-1]
g, d = decoupe(P, .5); print("\nCoupée en deux, même tracé :", [tuple(map(float, p)) for p in g], "...")
print("\nUn quart de cercle avec une seule courbe. Longueur de poignée k :")
for k in (.5, .5523, .6):
    r = [np.linalg.norm(casteljau([(1, 0), (1, k), (k, 1), (0, 1)], t)) for t in np.linspace(0, 1, 501)]
    print(f"  k = {k:.4f} : écart maximal au cercle {100*max(abs(np.array(r)-1)):.3f} %")
