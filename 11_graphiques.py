"""Les mêmes chiffres, deux graphiques, deux histoires."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = {"Robot A": 94.1, "Robot B": 95.0, "Robot C": 96.2, "Le nôtre": 96.8}
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4)); C = ["#9db8c9"]*3
a.bar(list(R), list(R.values()), color=["#e6194b", "#3cb44b", "#ffe119", "#4363d8"]); a.set_ylim(93.8, 97); a.set_title("LE NÔTRE ÉCRASE TOUT !", fontsize=13); a.grid(True)
y = range(len(R)); b.barh(list(R), list(R.values()), color=C+["#0f766e"], height=.6); b.invert_yaxis(); b.set_xlim(0, 118); b.set_xticks([])
for i, v in enumerate(R.values()): b.text(v+1.5, i, f"{v:.1f} %".replace(".", ","), va="center", weight="bold" if i == 3 else "normal")
b.set_title("Quatre robots proches : 94 à 97 % de trajets réussis", loc="left", fontsize=12)
for s in b.spines.values(): s.set_visible(False)
b.tick_params(length=0); plt.tight_layout(); plt.savefig("graphiques.webp", dpi=100)
h = lambda v: v-93.8
print(f"Vraie différence entre le nôtre et A : {96.8-94.1:.1f} points, soit {100*(96.8/94.1-1):.1f} %")
print(f"À gauche, sa barre est {h(96.8)/h(94.1):.0f} fois plus haute.")
print(f"Facteur de mensonge de Tufte : {(h(96.8)/h(94.1)-1)/(96.8/94.1-1):.0f}  (1 = honnête)")
print(f"\nDoubler le rayon d'un disque pour dire « deux fois plus » : surface x {2**2}. Le bon rayon : x {2**.5:.2f}")
