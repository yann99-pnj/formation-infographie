"""Un homme sur douze confond le rouge et le vert. Ta carte lui parle-t-elle ?"""
import numpy as np
from PIL import Image, ImageDraw
from couleur import hexa, lumiere, ecran, M1, M2
# Machado, Oliveira et Fernandes, 2009 : vision sans cônes verts (deutéranopie)
D = np.array([[.367322, .860646, -.227968], [.280085, .672501, .047413], [-.011820, .042940, .968881]])
voir = lambda c: np.clip(ecran(D @ lumiere(c)), 0, 1)
def ecart(a, b): return float(np.linalg.norm(M2 @ np.cbrt(M1 @ lumiere(a)) - M2 @ np.cbrt(M1 @ lumiere(b))))
P = {"feu rouge et vert": ("#c1440e", "#5b8c1a"), "bleu et orange": ("#1f6fb2", "#e8871e"), "rouge et vert, clartés différentes": ("#7a1414", "#a6d96a")}
print("paire                                   écart vu   écart en deutéranopie")
im = Image.new("RGB", (900, 300), "white"); d = ImageDraw.Draw(im); t = lambda c: tuple(int(x*255) for x in c)
for i, (n, (a, b)) in enumerate(P.items()):
    a, b = hexa(a), hexa(b); print(f"{n:38s} {ecart(a, b):8.2f} {ecart(voir(a), voir(b)):14.2f}")
    for j, f in enumerate((lambda c: c, voir)):
        x, y = i*300+10, j*150+10; d.rectangle([x, y, x+138, y+130], fill=t(f(a))); d.rectangle([x+140, y, x+278, y+130], fill=t(f(b)))
print("\nEn dessous de 0,10 environ, deux aplats voisins deviennent difficiles à séparer.")
im.save("daltonisme.webp", quality=95)
