"""Allumer les bons pixels : la droite de Bresenham, puis l'anticrénelage."""
import numpy as np
def bresenham(x0, y0, x1, y1):
    """Que des entiers et des additions : pensé en 1962 pour une table traçante. Pente entre 0 et 1."""
    P = []; dx, dy = x1-x0, y1-y0; e = 2*dy-dx; y = y0
    for x in range(x0, x1+1):
        P.append((x, y))
        if e > 0: y += 1; e -= 2*dx
        e += 2*dy
    return P
g = [["."]*24 for _ in range(8)]
for x, y in bresenham(0, 0, 23, 7): g[7-y][x] = "#"
print("\n".join("".join(l) for l in g))
def couverture(n=8, sur=1):
    """Part de chaque pixel couverte par le demi-plan sous la droite y = 0,29 x + 1."""
    s = (np.arange(24*sur)+.5)/sur, (np.arange(n*sur)+.5)/sur
    X, Y = np.meshgrid(*s); f = (Y < .29*X+1).astype(float)
    return f.reshape(n, sur, 24, sur).mean((1, 3))[::-1]
print("\nUn bord, un échantillon par pixel, puis seize :")
for s in (1, 4): print("\n".join("".join(" .:-=+*%@"[int(v*8)] for v in l) for l in couverture(sur=s))); print()
v = .29*.5*24*24+24
for s in (1, 2, 4, 8): print(f"{s*s:3d} échantillons : surface {couverture(sur=s).sum():7.2f} pixels")
print(f"  surface exacte   : {v:7.2f} pixels")
