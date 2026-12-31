"""Outils de couleur : sRVB, lumière réelle, OKLCH, contraste. Sert dans toute la formation."""
import numpy as np
def hexa(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)])/255
def ecrit(c): return "#" + "".join(f"{round(float(np.clip(x, 0, 1))*255):02x}" for x in c)
def lumiere(c):                                    # sRVB -> lumière réelle
    c = np.asarray(c, float); return np.where(c <= .04045, c/12.92, ((np.maximum(c, 0)+.055)/1.055)**2.4)
def ecran(l):                                      # l'inverse
    l = np.asarray(l, float); return np.where(l <= .0031308, 12.92*l, 1.055*np.maximum(l, 0)**(1/2.4)-.055)
M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]])
M2 = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]])
def oklch(c):
    L, a, b = M2 @ np.cbrt(M1 @ lumiere(c)); return L, np.hypot(a, b), np.degrees(np.arctan2(b, a)) % 360
def depuis_oklch(L, C, H):
    """Rend une couleur affichable : baisse la vivacité si l'écran ne peut pas suivre."""
    while True:
        h = np.radians(H); l = np.linalg.inv(M1) @ (np.linalg.inv(M2) @ [L, C*np.cos(h), C*np.sin(h)])**3
        if (l > -.002).all() and (l < 1.002).all() or C < 1e-3: return ecran(np.clip(l, 0, 1))
        C *= .98
def clarte(c): return float(lumiere(c) @ [.2126, .7152, .0722])
def contraste(a, b):
    a, b = sorted((clarte(a), clarte(b))); return (b+.05)/(a+.05)
