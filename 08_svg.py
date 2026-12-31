"""Écrire une image avec du texte : trois icônes, un fichier, toutes les tailles."""
import io
from PIL import Image, ImageDraw
TRAIT = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
ICONES = {
 "robot":    '<rect x="5" y="9" width="14" height="10" rx="2.5"/><path d="M12 9V5M9.5 19v2M14.5 19v2M2.5 13v3M21.5 13v3"/><circle cx="12" cy="4" r="1"/><path d="M9.5 13.5v1M14.5 13.5v1"/>',
 "batterie": '<rect x="2.5" y="7.5" width="16" height="9" rx="2"/><path d="M21.5 11v2M6 10.5v3M9.5 10.5v3"/>',
 "alerte":   '<path d="M12 4L21 19.5H3Z"/><path d="M12 10v4M12 16.8v.2"/>'}
for nom, dessin in ICONES.items():
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" {TRAIT}>{dessin}</svg>'
    open(f"icone_{nom}.svg", "w").write(s); print(f"icone_{nom}.svg : {len(s)} octets, nette à toutes les tailles")
g = "".join(f'<g transform="translate({i*30+3} 3)">{d}</g>' for i, d in enumerate(ICONES.values()))
open("icones.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 30" {TRAIT.replace("currentColor", "#0f766e")}><rect width="90" height="30" fill="#f4f1ea" stroke="none"/>{g}</svg>')
print("\nLa même forme en pixels :")
for n in (24, 96, 512, 2048):
    im = Image.new("L", (n*4, n*4), 255); d = ImageDraw.Draw(im); k = n*4/24
    d.rounded_rectangle([2.5*k, 7.5*k, 18.5*k, 16.5*k], 2*k, outline=0, width=int(2*k))
    b = io.BytesIO(); im.resize((n, n), Image.LANCZOS).save(b, "PNG", optimize=True); print(f"  PNG {n:4d} x {n:<4d} : {len(b.getvalue()):6d} octets")
