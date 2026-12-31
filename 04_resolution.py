"""Combien de pixels pour imprimer ? Et jusqu'où peut-on agrandir ?"""
FORMATS = {"Carte de visite": (85, 55, 300), "A4 lu en main": (210, 297, 300), "A3 affiché au mur": (297, 420, 200),
           "A0, poster de congrès": (841, 1189, 150), "Bâche de 4 x 3 m": (4000, 3000, 30)}
print("support                    ppp      pixels         millions   poids brut")
for n, (l, h, p) in FORMATS.items():
    x, y = round(l/25.4*p), round(h/25.4*p)
    print(f"{n:24s} {p:4d}  {x:6d} x {y:<6d} {x*y/1e6:8.1f} {x*y*3/1e6:9.0f} Mo")
print("\nUne photo de téléphone de 4000 x 3000 pixels :")
for p in (300, 200, 150, 72): print(f"  à {p:3d} ppp : {4000/p*2.54:5.0f} x {3000/p*2.54:3.0f} cm")
print("\nPixels par pouce que l'œil distingue (une minute d'angle) :")
for d in (.3, 1, 3, 10): print(f"  à {d:4.1f} m : {.0254/(d*.000290888):5.0f} ppp")
