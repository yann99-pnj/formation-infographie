"""PNG, JPEG, WebP : la même image, cinq poids. Photo et dessin ne veulent pas le même format."""
import io, numpy as np
from PIL import Image, ImageDraw
from sklearn.datasets import load_sample_image          # une vraie photo, livrée avec scikit-learn
photo = Image.fromarray(load_sample_image("china.jpg"))
dessin = Image.new("RGB", photo.size, "#f4f1ea"); d = ImageDraw.Draw(dessin)
for i in range(6): d.rounded_rectangle([40+i*95, 120+(i % 2)*90, 120+i*95, 300+(i % 2)*60], 14, fill=("#0f766e", "#e4572e")[i % 2])
d.line([20, 380, 620, 380], fill="#222", width=4)
def poids(im, **k):
    b = io.BytesIO(); im.save(b, **k); r = np.asarray(Image.open(io.BytesIO(b.getvalue())).convert("RGB"), float)
    e = ((r-np.asarray(im, float))**2).mean()
    return len(b.getvalue())/1024, (99 if e == 0 else 10*np.log10(255**2/e))
brut = photo.size[0]*photo.size[1]*3/1024
print(f"{photo.size[0]} x {photo.size[1]} pixels, {brut:.0f} Ko sans compression\n")
print("format               photo              dessin")
for n, k in (("PNG", dict(format="PNG", optimize=True)), ("JPEG qualité 90", dict(format="JPEG", quality=90)), ("JPEG qualité 60", dict(format="JPEG", quality=60)),
             ("JPEG qualité 15", dict(format="JPEG", quality=15)), ("WebP qualité 80", dict(format="WEBP", quality=80)), ("WebP sans perte", dict(format="WEBP", lossless=True))):
    a, b = poids(photo, **k), poids(dessin, **k)
    s = lambda q: "exact  " if q == 99 else f"{q:4.0f} dB"
    print(f"{n:17s} {a[0]:6.0f} Ko {s(a[1])}   {b[0]:6.1f} Ko {s(b[1])}")
print("\nEnregistrer en JPEG qualité 75, recadrer d'un pixel, recommencer :")
x = photo
for i in range(1, 21):
    b = io.BytesIO(); x.save(b, "JPEG", quality=75); x = Image.open(io.BytesIO(b.getvalue())).convert("RGB").crop((1, 1, *x.size))
    if i in (1, 5, 20):
        e = ((np.asarray(x, float)-np.asarray(photo.crop((i, i, *photo.size)), float))**2).mean(); print(f"  {i:2d} fois : {10*np.log10(255**2/e):.1f} dB")
