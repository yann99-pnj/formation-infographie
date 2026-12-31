"""Superposer des calques : transparence, modes de fusion, masque."""
import numpy as np
from PIL import Image
from couleur import lumiere, ecran
H, W = 300, 300
y, x = np.mgrid[0:H, 0:W]/300
fond = np.stack([.15+.75*x, .35+.4*(1-y), .75-.3*x], -1)
disque = np.clip((.36-np.hypot(x-.5, y-.5))*150, 0, 1)[..., None]          # masque, bord adouci
calque = np.ones((H, W, 3))*[.95, .45, .15]
def pose(mode, opacite=1.):
    m = {"Normal": calque, "Produit": fond*calque, "Écran": 1-(1-fond)*(1-calque),
         "Incrustation": np.where(fond < .5, 2*fond*calque, 1-2*(1-fond)*(1-calque))}[mode]
    a = disque*opacite; return fond*(1-a)+m*a
im = np.concatenate([pose(m) for m in ("Normal", "Produit", "Écran", "Incrustation")], 1)
Image.fromarray((im*255).astype(np.uint8)).save("fusion.webp", quality=92)
f, c = fond[150, 150], calque[150, 150]
print("Au centre. Fond :", f.round(2), " calque :", c.round(2))
for m in ("Normal", "Produit", "Écran", "Incrustation"): print(f"  {m:13s}", pose(m)[150, 150].round(2))
print("\n50 % de blanc sur du noir :")
print("  mélange naïf des nombres     :", round(.5*255), "sur 255")
print("  mélange de la lumière réelle :", round(float(ecran(.5))*255), "sur 255")
