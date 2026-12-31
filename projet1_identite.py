"""Projet 1 : un logo et sa charte, écrits en SVG. Change le nom, la couleur, l'angle : tout suit."""
from couleur import hexa, ecrit, oklch, depuis_oklch, contraste
NOM, BASE = "roulo", "#0f766e"
L, C, H = oklch(hexa(BASE))
FONCE, CLAIR, ACCENT = (ecrit(depuis_oklch(*t)) for t in ((.27, .05, H), (.96, .02, H), (.7, .17, H+215)))
def signe(c1, c2):
    """Une roue et son trajet : un anneau ouvert, une trace, un moyeu. Dessiné sur une grille de 48."""
    return (f'<path d="M24 6a18 18 0 1 0 18 18" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M24 42H44" stroke="{c1}" stroke-width="7" stroke-linecap="round"/><circle cx="24" cy="24" r="5.5" fill="{c2}"/>')
def logo(c1, c2, texte):
    return (f'{signe(c1, c2)}<text x="58" y="36" font-family="Inter, Arial, sans-serif" font-weight="700" font-size="36" letter-spacing="-1.4" fill="{texte}">{NOM}</text>')
def fichier(nom, w, h, corps):
    open(nom, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{corps}</svg>')
fichier("logo.svg", 168, 48, logo(BASE, ACCENT, FONCE))
fichier("logo_signe.svg", 48, 48, signe(BASE, ACCENT))
fichier("logo_noir.svg", 168, 48, logo("#000", "#000", "#000"))
g = lambda x, y, k, c: f'<g transform="translate({x} {y}) scale({k})">{c}</g>'
t = lambda x, y, s, gras=0, c=FONCE, n=15: f'<text x="{x}" y="{y}" font-family="Inter, Arial, sans-serif" font-size="{n}" font-weight="{700 if gras else 400}" fill="{c}">{s}</text>'
p = f'<rect width="960" height="600" fill="#fff"/>' + g(50, 60, 2.4, logo(BASE, ACCENT, FONCE))
p += f'<rect x="500" y="0" width="230" height="230" fill="{FONCE}"/>' + g(540, 80, .9, logo(CLAIR, ACCENT, CLAIR)) + f'<rect x="730" y="0" width="230" height="230" fill="{ACCENT}"/>' + g(770, 80, .9, logo("#111", "#111", "#111"))
for i, (c, n) in enumerate(((BASE, "Principale"), (FONCE, "Texte"), (CLAIR, "Fond"), (ACCENT, "Accent"))):
    x = 50+i*110; p += f'<rect x="{x}" y="290" width="96" height="96" fill="{c}" stroke="{FONCE}" stroke-opacity=".15"/>' + t(x, 408, n, 1) + t(x, 428, c)
p += t(530, 300, "Espace libre : la largeur du moyeu, tout autour", 1) + f'<rect x="530" y="318" width="232" height="88" fill="none" stroke="{ACCENT}" stroke-dasharray="5 4"/>' + g(562, 338, 1, logo(BASE, ACCENT, FONCE))
p += t(50, 490, "Tailles : 96, 48, 24 et 16 pixels", 1) + "".join(g(x, 510, k, signe(BASE, ACCENT)) for x, k in ((50, 1.6), (150, 1), (220, .5), (264, .34)))
p += t(530, 490, "Une seule couleur : gravure, tampon, fax", 1) + g(530, 510, 1, logo("#000", "#000", "#000"))
fichier("charte.svg", 960, 600, p)
print(f"Principale {BASE}, texte {FONCE}, fond {CLAIR}, accent {ACCENT}\n")
for n, a, b in (("texte sur fond clair", FONCE, CLAIR), ("principale sur blanc", BASE, "#ffffff"), ("accent sur blanc", ACCENT, "#ffffff"), ("noir sur accent", "#111111", ACCENT)):
    r = contraste(hexa(a), hexa(b)); print(f"  {n:22s} {r:5.1f} : 1  {'texte et titres' if r >= 4.5 else 'grands titres seulement' if r >= 3 else 'décor seulement, jamais de texte'}")
