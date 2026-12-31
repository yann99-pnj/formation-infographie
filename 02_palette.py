"""Construire une palette à partir d'une seule couleur, avec des clartés vraiment régulières."""
import colorsys
from PIL import Image, ImageDraw
from couleur import hexa, ecrit, oklch, depuis_oklch, clarte, contraste
BASE = "#0f766e"; L, C, H = oklch(hexa(BASE))
print(f"Couleur de départ {BASE} : clarté {L:.2f}, vivacité {C:.2f}, teinte {H:.0f} degrés\n")
print("La même « clarté » en TSL trompe l'œil, celle d'OKLCH non :")
for n, h in (("jaune", 60), ("vert", 120), ("bleu", 240)):
    t = colorsys.hls_to_rgb(h/360, .5, 1); print(f"  {n:6s} TSL clarté 50 %  -> OKLCH {oklch(t)[0]:.2f}")
rampe = [depuis_oklch(l, C*(1-abs(l-.55)*1.1), H) for l in (.97, .9, .8, .7, .6, .5, .4, .3, .2)]
print("\nRampe :", " ".join(ecrit(c) for c in rampe))
print("Texte foncé sur fond le plus clair :", round(contraste(rampe[7], rampe[0]), 1), ": 1")
acc = depuis_oklch(.68, .16, H+180); voisin = depuis_oklch(.6, .1, H+40)
print("Accent (teinte opposée) :", ecrit(acc), "  voisine :", ecrit(voisin))
im = Image.new("RGB", (900, 250), "white"); d = ImageDraw.Draw(im)
for i, c in enumerate(rampe): d.rectangle([i*100, 0, i*100+99, 150], fill=ecrit(c))
for i, c in enumerate([rampe[7], hexa(BASE), voisin, acc, rampe[0]]): d.rectangle([i*180, 160, i*180+179, 250], fill=ecrit(c))
im.save("palette.webp", quality=95)
