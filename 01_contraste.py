"""Ce texte se lit-il ? La règle internationale WCAG, en cinq lignes."""
from couleur import hexa, contraste
PAIRES = [("noir sur blanc", "#000000", "#ffffff"), ("gris moyen sur blanc", "#767676", "#ffffff"),
          ("gris clair sur blanc", "#aaaaaa", "#ffffff"), ("jaune sur blanc", "#ffd500", "#ffffff"),
          ("jaune sur noir", "#ffd500", "#000000"), ("rouge sur vert", "#d62828", "#2a9d3a"),
          ("blanc sur bleu", "#ffffff", "#1d4ed8"), ("blanc sur orange", "#ffffff", "#f28c28")]
print("paire                   rapport   texte normal (4,5)   grand titre (3)")
for nom, a, b in PAIRES:
    r = contraste(hexa(a), hexa(b))
    print(f"{nom:22s} {r:6.1f} : 1 {'oui' if r >= 4.5 else 'NON':>13s} {'oui' if r >= 3 else 'NON':>17s}")
