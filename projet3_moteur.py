"""Projet 3 : un moteur de rendu 3D, sans bibliothèque 3D. Triangles, profondeur, lumière."""
import numpy as np, time
from PIL import Image
def boite(c, t, coul):
    s = np.array([[x, y, z] for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)])*t+c
    F = [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)]
    return [(s[[a, b, d]], None, coul) for a, b, d2, d in F for a, b, d in ((a, b, d2), (a, d2, d))]
def roue(c, r, e, coul, n=28):
    T = []; A = np.linspace(0, 2*np.pi, n+1); q = lambda a, y: np.array([np.cos(a), 0, np.sin(a)])*r+[0, y, 0]
    for a, b in zip(A, A[1:]):
        na, nb = q(a, 0)/r, q(b, 0)/r; p = [q(a, -e/2), q(b, -e/2), q(b, e/2), q(a, e/2)]
        T += [(np.array([p[0], p[1], p[2]])+c, np.array([na, nb, nb]), coul), (np.array([p[0], p[2], p[3]])+c, np.array([na, nb, na]), coul)]
        for y in (-e/2, e/2): T.append((np.array([[0, y, 0], q(a, y), q(b, y)])+c, None, coul))
    return T
ROBOT = boite([0, 0, .42], [1.5, .9, .34], (.12, .5, .46)) + boite([0, 0, .62], [1.5, .9, .06], (.93, .42, .16)) + boite([-.1, 0, .86], [.8, .6, .42], (.93, .9, .82))
for x in (-.48, .48):
    for y in (-.53, .53): ROBOT += roue(np.array([x, y, .22]), .22, .13, (.16, .16, .18))
SOL = boite([0, 0, -.02], [3.2, 3.2, .04], (.8, .8, .78))
LUM = np.array([.45, -.55, .8]); LUM /= np.linalg.norm(LUM)
def rendu(angle, W=360, H=270, sur=2):
    w, h = W*sur, H*sur; a = np.radians(angle); oeil = np.array([4.2*np.cos(a), 4.2*np.sin(a), 2.3]); vise = np.array([0, 0, .4])
    av = (vise-oeil)/np.linalg.norm(vise-oeil); dr = np.cross(av, [0, 0, 1]); dr /= np.linalg.norm(dr); ht = np.cross(dr, av); foc = 1.55*h
    img = np.ones((h, w, 3))*[.96, .95, .92]; Z = np.full((h, w), np.inf); n_tri = 0
    for P, N, coul in ROBOT+SOL:
        Q = P-oeil; z = Q @ av; u, v = w/2+foc*(Q @ dr)/z, h/2-foc*(Q @ ht)/z              # projection
        aire = (u[1]-u[0])*(v[2]-v[0])-(u[2]-u[0])*(v[1]-v[0])
        x0, x1, y0, y1 = max(0, int(u.min())), min(w-1, int(u.max())+1), max(0, int(v.min())), min(h-1, int(v.max())+1)
        if abs(aire) < 1e-9 or x0 >= x1 or y0 >= y1: continue
        X, Y = np.meshgrid(np.arange(x0, x1+1)+.5, np.arange(y0, y1+1)+.5)
        b1 = ((X-u[0])*(v[2]-v[0])-(u[2]-u[0])*(Y-v[0]))/aire; b2 = ((u[1]-u[0])*(Y-v[0])-(X-u[0])*(v[1]-v[0]))/aire; b0 = 1-b1-b2
        iz = b0/z[0]+b1/z[1]+b2/z[2]; zz = 1/np.where(iz > 0, iz, 1e-9)                         # profondeur, en perspective juste
        zone = Z[y0:y1+1, x0:x1+1]; m = (b0 >= 0) & (b1 >= 0) & (b2 >= 0) & (zz < zone)
        if not m.any(): continue
        n_tri += 1; bar = np.stack([b0/z[0], b1/z[1], b2/z[2]], -1)[m]*zz[m][:, None]; pos = bar @ P
        n = np.cross(P[1]-P[0], P[2]-P[0]) if N is None else bar @ N
        n = n/np.linalg.norm(n, axis=-1, keepdims=True); vue = oeil-pos; vue /= np.linalg.norm(vue, axis=1, keepdims=True)
        n = np.where(((n*vue).sum(1) < 0)[:, None], -n, n)
        dif = np.clip(n @ LUM, 0, 1); demi = LUM+vue; demi /= np.linalg.norm(demi, axis=1, keepdims=True)
        bri = np.clip((n*demi).sum(1), 0, 1)**60                                             # reflet de Blinn-Phong
        zone[m] = zz[m]; img[y0:y1+1, x0:x1+1][m] = np.clip((.32+.75*dif)[:, None]*coul+.35*bri[:, None], 0, 1)
    img = img.reshape(H, sur, W, sur, 3).mean((1, 3)); return Image.fromarray((img*255).astype(np.uint8)), n_tri
if __name__ == "__main__":
    t = time.time(); im, n = rendu(-55, 720, 540); print(f"{len(ROBOT+SOL)} triangles, {n} ont touché l'image"); im.save("robot3d.webp", quality=92)
    V = [rendu(a)[0] for a in range(-55, 305, 12)]; V[0].save("tour.webp", save_all=True, append_images=V[1:], duration=80, loop=0, quality=80)
    print(f"{len(V)} images pour faire le tour. tour.webp est prêt.")
