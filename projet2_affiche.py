"""Projet 2 : une affiche A3 prête pour l'imprimeur. CMJN, fond perdu, traits de coupe."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import CMYKColor
import pypdfium2
mm = 72/25.4; L, H, PERDU, MARGE = 297, 420, 3, 12            # tout est en millimètres
VERT, NUIT, ORANGE, PAPIER = CMYKColor(.87, .33, .55, .15), CMYKColor(.85, .6, .6, .7), CMYKColor(0, .62, .85, 0), CMYKColor(.03, .02, .06, 0)
c = canvas.Canvas("affiche.pdf", pagesize=((L+2*MARGE)*mm, (H+2*MARGE)*mm)); c.setTitle("Portes ouvertes robotique")
c.setTrimBox((MARGE*mm, MARGE*mm, (L+MARGE)*mm, (H+MARGE)*mm)); c.setBleedBox(((MARGE-PERDU)*mm, (MARGE-PERDU)*mm, (L+MARGE+PERDU)*mm, (H+MARGE+PERDU)*mm))
c.scale(mm, mm); c.translate(MARGE, MARGE)
def boite(x, y, l, h, coul): c.setFillColor(coul); c.rect(x, y, l, h, stroke=0, fill=1)
def texte(x, y, s, corps, coul, gras=True): c.setFillColor(coul); c.setFont("Helvetica-Bold" if gras else "Helvetica", corps/mm); c.drawString(x, y, s)
boite(-PERDU, -PERDU, L+2*PERDU, H+2*PERDU, PAPIER); boite(-PERDU, -PERDU, L+2*PERDU, 128+PERDU, VERT)
# le robot : quelques formes, sur une grille de 11 mm
c.setLineCap(1); u = 11; x0, y0 = 5*u, 128
c.setStrokeColor(NUIT); c.setLineWidth(5)
boite(x0+2*u, y0+2*u, 12*u, 5*u, NUIT); boite(x0+2*u, y0+7*u, 12*u, 1*u, ORANGE); boite(x0+5*u, y0+8*u, 6*u, 3.4*u, VERT)
for x in (4.2, 11.8):
    c.setFillColor(PAPIER); c.circle(x0+x*u, y0+1.75*u, 1.6*u, stroke=1, fill=1); c.setFillColor(ORANGE); c.circle(x0+x*u, y0+1.75*u, .45*u, stroke=0, fill=1)
for x in (3.6, 5): c.setFillColor(PAPIER); c.circle(x0+x*u, y0+5*u, .42*u, stroke=0, fill=1)
texte(22, 362, "Viens voir", 98, NUIT); texte(22, 328, "rouler un robot", 98, NUIT)
texte(22, 303, "Quarante minutes, sans rien savoir au départ.", 32, VERT, False)
texte(22, 88, "Samedi 13 mars, 10 h à 17 h", 52, PAPIER); texte(22, 62, "École d'ingénieurs, atelier 3", 40, PAPIER, False); texte(22, 24, "Entrée libre. Dès 12 ans.", 40, PAPIER)
c.setStrokeColor(CMYKColor(1, 1, 1, 1)); c.setLineWidth(.09)
for x in (0, L):
    for y, s in ((-PERDU-1, -1), (H+PERDU+1, 1)): c.line(x, y, x, y+7*s)
for y in (0, H):
    for x, s in ((-PERDU-1, -1), (L+PERDU+1, 1)): c.line(x, y, x+7*s, y)
c.save()
pypdfium2.PdfDocument("affiche.pdf")[0].render(scale=.62).to_pil().convert("RGB").save("affiche.webp", quality=88)
print(f"affiche.pdf : page {L} x {H} mm, fond perdu {PERDU} mm, couleurs CMJN")
for n, x in (("vert", VERT), ("nuit", NUIT), ("orange", ORANGE)): print(f"  {n:7s} encre totale {100*(x.cyan+x.magenta+x.yellow+x.black):3.0f} %  (limite courante : 300 %)")
print("\nÀ quelle distance se lisent les textes ? (environ 3 m par centimètre de hauteur de lettre)")
for s, corps in (("titre", 98), ("date", 52), ("lieu", 40), ("sous-titre", 32)): print(f"  {s:11s} corps {corps:3d} points : majuscule de {.72*corps/mm/10:.1f} cm, jusqu'à {3*.72*corps/mm/10:.0f} m")
