#!/usr/bin/env python3
"""MANUAL bespoke model: Cornelius Hedges Elementary School (89000765).

Hand-sculpted from nomination Section 7 + continuation + Photos PDF
pp.1,3,5,7,9 viewed (cache-first, no NPS fetch), NOT the generic
generator. No photo textures.
Evidence: 1-story brick Colonial Revival school, domestic scale, large
"E" plan: projecting side-gable central pavilion (5-bay, veranda-like
porch on chamfered columns, recessed-arch double-door entry with
semicircular fanlight) flanked by recessed halls terminating at
protruding gable-ended wings; buff-brick corner quoining; numerous
interior double chimneys; multi-light wooden double-hung windows
regularly spaced (9/9 main block, 6/6-12/20 elsewhere), stone sills,
end-brick flat lintels; brick light rose to deep purple; simple wood
frieze at close-cropped eaves, blind lunettes in gable ends; concrete
foundation two steps above grade; green asphalt shingle roof. Side
entries at gable ends of wings (16-light doors, 5-light transoms).
1932 wings lengthened, 1958 cross wing rear of north wing, 1986
library expansion -- same brick/detailing. Noncontributing cottage
rear omitted.
Frame: U=ENE (west front -U to east rear +U), V=SSE along front
(north -V). Footprint U[-37.3,34.3] V[-38.6,28.7] is ML-solid: it
fills the E courtyard and merges additions (FLAG). E-plan masses
sculpted inside its west/north/south edges: pavilion U[-34,-12]
V[-11,11], halls U[-29.5,-12] V[+-11,+-20], north wing U[-36.7,27]
V[-35,-23], south wing U[-37.3,22] V[16,28.7], gym/auditorium spine
U[-12,10] V[-14,14] taller (vaulted ceiling). Heights: eave ~5.1m
(Overture 6.01m between eave/ridge), wing/pavilion ridges 7.6-7.8m,
gym ridge 8.2m, chimneys 8.95m by photo.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'e1d58a16-6319-4fb7-ac72-ca41038fc589','version':2,
  'outline':[[-114.3035626,48.1916361],[-114.303711,48.1920263],[-114.3038408,48.1920044],[-114.3037937,48.1918805],[-114.3045907,48.1917457],[-114.3045675,48.1916848],[-114.3044741,48.1917006],[-114.3044447,48.1916233],[-114.3045034,48.1916134],[-114.304436,48.1914362],[-114.3043829,48.1914452],[-114.3043538,48.1913685],[-114.3044505,48.1913522],[-114.3044224,48.1912785],[-114.3036506,48.1914089],[-114.3036669,48.1914517],[-114.3035893,48.1914648],[-114.3036489,48.1916215],[-114.3035626,48.1916361]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "89000765", "e1d58a16-6319-4fb7-ac72-ca41038fc589"
U = (0.970, 0.244); V = (0.244, -0.970)  # ENE rear, SSE along front
WIN = (1.55, 4.15)  # tall multi-light classroom windows

def pt(u, v): return [U[0]*u + V[0]*v, U[1]*u + V[1]*v]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return pt(u0, v0), pt(u1, v1)
    def vol(u0, u1, v0, v1, h0, h1, mat="wall"):
        ref = pt((u0+u1)/2, (v0+v1)/2)
        for a, b in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                     seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref
    def rq(mat, a, b, c, d):
        g.quad(mat, P(pt(a[0], a[1]), a[2]), P(pt(b[0], b[1]), b[2]),
               P(pt(c[0], c[1]), c[2]), P(pt(d[0], d[1]), d[2]), u=6, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(pt(a[0], a[1]), a[2]), P(pt(b[0], b[1]), b[2]),
                   P(pt(c[0], c[1]), c[2]))
    def gable_u(u0, u1, v0, v1, eave, ridge):
        """Gable roof ridge along U (gable ends west/east)."""
        vc = (v0+v1)/2
        rq("roof", (u0-0.3, v1+0.3, eave), (u1+0.3, v1+0.3, eave), (u1+0.3, vc, ridge), (u0-0.3, vc, ridge))
        rq("roof", (u1+0.3, v0-0.3, eave), (u0-0.3, v0-0.3, eave), (u0-0.3, vc, ridge), (u1+0.3, vc, ridge))
        tri("wall", (u0, v0, eave), (u0, v1, eave), (u0, vc, ridge))
        tri("wall", (u1, v1, eave), (u1, v0, eave), (u1, vc, ridge))
        return vc
    def gable_v(u0, u1, v0, v1, eave, ridge):
        """Gable roof ridge along V (slope facing west front)."""
        uc = (u0+u1)/2
        rq("roof", (u0-0.3, v0-0.3, eave), (u0-0.3, v1+0.3, eave), (uc, v1+0.3, ridge), (uc, v0-0.3, ridge))
        rq("roof", (u1+0.3, v1+0.3, eave), (u1+0.3, v0-0.3, eave), (uc, v0-0.3, ridge), (uc, v1+0.3, ridge))
        tri("wall", (u1, v0, eave), (u0, v0, eave), (uc, v0, ridge))
        tri("wall", (u0, v1, eave), (u1, v1, eave), (uc, v1, ridge))
        return uc
    def win(u, v, du, dv, ref, w=1.15):
        a, b = seg(u-du*3, v-dv*3, u+du*3, v+dv*3)
        B.window(a, b, 0.5, w, WIN[0], WIN[1], mullions=2, transom=True, ref=ref)
    def quoins(u, v, du, dv, ref, h1=5.1):
        # buff-brick corner quoining: alternating trim blocks on both faces
        for i in range(9):
            h0 = 0.35 + i*0.53
            a, b = seg(u-du*2, v-dv*2, u+du*2, v+dv*2)
            B.rect(a, b, 0.5, 0.62 if i % 2 else 0.44, h0, h0+0.4, "trim", 0.07, ref)
    def frieze(u0, v0, u1, v1, ref, h=5.1):
        a, b = seg(u0, v0, u1, v1)
        B.strip(a, b, h-0.32, h-0.05, "trim", 0.09, ref)
    def chimney(u, v, h1=8.8):
        vol(u-0.55, u+0.55, v-0.4, v+0.4, 6.2, h1, "wall")
        vol(u-0.65, u+0.65, v-0.5, v+0.5, h1-0.18, h1, "trim")

    # masses: concrete foundation strip + brick walls
    masses = [
        # (u0,u1,v0,v1,eave,ridge,kind)
        (-34, -12, -11, 11, 5.25, 7.85, "v"),      # central pavilion
        (-29.5, -12, -20, -11, 4.85, 6.9, "v"),    # north hall
        (-29.5, -12, 11, 20, 4.85, 6.9, "v"),      # south hall
        (-36.7, 27, -35, -23, 5.1, 7.65, "u"),     # north wing (+1958 rear)
        (-37.3, 22, 16, 28.7, 5.1, 7.65, "u"),     # south wing
        (-8, 12, -14, 14, 5.9, 8.2, "u"),          # gym/auditorium spine
    ]
    refs = []
    for (u0, u1, v0, v1, eave, ridge, kind) in masses:
        ref = vol(u0, u1, v0, v1, 0, 0.45, "trim")
        vol(u0, u1, v0, v1, 0.45, eave, "wall")
        (gable_v if kind == "v" else gable_u)(u0, u1, v0, v1, eave, ridge)
        refs.append(ref)
    refP, refHN, refHS, refN, refS, refG = refs

    # frieze + quoining on street-facing corners
    frieze(-34, -11, -34, 11, refP, 5.25)
    frieze(-36.7, -35, 27, -35, refN); frieze(-37.3, 28.7, 22, 28.7, refS)
    frieze(-36.7, -35, -36.7, -23, refN); frieze(-37.3, 16, -37.3, 28.7, refS)
    for (u, v, du, dv, ref) in [(-34, -11, 0, 1, refP), (-34, 11, 0, 1, refP),
            (-36.7, -35, 0, 1, refN), (-36.7, -23, 0, 1, refN),
            (-37.3, 16, 0, 1, refS), (-37.3, 28.7, 0, 1, refS)]:
        quoins(u, v, du, dv, ref)
    for (u, v, ref) in [(-34, -11, refP), (-34, 11, refP), (-36.7, -35, refN),
                        (-37.3, 28.7, refS)]:
        quoins(u, v, 1, 0, ref)

    # veranda porch across 5-bay pavilion: shed roof, chamfered columns
    vol(-36.3, -34, -11, 11, 0, 0.4, "trim")
    rq("roof", (-36.55, -11.3, 4.35), (-36.55, 11.3, 4.35), (-33.9, 11.3, 4.95), (-33.9, -11.3, 4.95))
    a, b = seg(-36.55, -11.3, -36.55, 11.3)
    B.strip(a, b, 4.05, 4.35, "trim", 0.05, refP)
    for v in (-10.4, -6.9, -3.5, 3.5, 6.9, 10.4):
        vol(-36.35, -36.05, v-0.15, v+0.15, 0.4, 4.05, "trim")
    # recessed-arch double entry + semicircular fanlight, steps
    a, b = seg(-34, -4, -34, 4)
    B.arch(a, b, 0.5, 2.3, 0.4, 4.35, mat="trim", ref=refP)
    B.door(a, b, 0.5, w=1.85, h0=0.4, h1=3.35, ref=refP)
    B.disc(a, b, 0.5, 1.7, 3.85, "accent", 0.1, ref=refP)
    B.steps(a, b, 0.5, w=2.6, top=0.4, nsteps=2, ref=refP)
    # pavilion 5 bays: two windows each side of entry
    for v in (-8.6, -4.6, 4.6, 8.6):
        win(-34, v, 0, 1, refP, w=1.3)
    # recessed halls front windows
    for v in (-17.8, -14.6, 14.6, 17.8):
        win(-29.5, v, 0, 1, refHN if v < 0 else refHS)
    # wing west gable ends: side entry + blind lunette + flanking windows
    for (u, vc, ref) in [(-36.7, -29, refN), (-37.3, 22.35, refS)]:
        a, b = seg(u, vc-4, u, vc+4)
        B.door(a, b, 0.5, w=1.15, h0=0.4, h1=3.1, ref=ref, transom_h=0.5)
        B.disc(a, b, 0.5, 0.95, 6.35, "trim", 0.09, ref=ref)  # blind lunette
        win(u, vc-3.6, 0, 1, ref); win(u, vc+3.6, 0, 1, ref)
        B.steps(a, b, 0.5, w=1.7, top=0.4, nsteps=2, ref=ref)
    # long wing elevations: regular classroom windows N outer / S outer,
    # courtyard faces, hall/gym courtyard windows
    for u in range(-32, 25, 4):
        win(u, -35, 1, 0, refN)
    for u in range(-33, 20, 4):
        win(u, 28.7, 1, 0, refS)
    for u in range(-24, 24, 4):
        win(u, -23, 1, 0, refN)   # north wing courtyard face
    for u in range(-24, 20, 4):
        win(u, 16, 1, 0, refS)    # south wing courtyard face
    for v in (-10, -6, -2, 2, 6, 10):
        win(12, v, 0, 1, refG)    # gym east (courtyard) tall windows
    for u in (-6, 0, 6):
        win(u, -14, 1, 0, refG); win(u, 14, 1, 0, refG)
    # east rear doors to courtyard
    a, b = seg(12, -3, 12, 3)
    B.door(a, b, 0.5, w=1.6, h0=0.4, h1=3.1, ref=refG)
    # numerous interior double chimneys along ridges
    for (u, v) in [(-23, -6), (-23, 6), (-30, -29), (-8, -29), (14, -29),
                   (-31, 22.35), (-10, 22.35), (12, 22.35), (-2, 0)]:
        chimney(u, v, 9.0 if (u, v) == (-2, 0) else 8.95)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("brick")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Cornelius Hedges Elementary School",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 3,
             "wallColor": [0.52, 0.32, 0.28, 1],   # rose-to-purple brick
             "roofColor": [0.28, 0.38, 0.32, 1],   # green asphalt shingles
             "accentColor": [0.16, 0.19, 0.22, 1],
             "eaveHeightM": 5.25, "totalHeightM": 9.0,
             "heightNote": "Manual model from nomination S7+photos pp.1,3,5,7,9; E-plan Colonial Revival, pavilion eave 5.25m ridge 7.85m, gym ridge 8.2m (Overture 6.01m between); ML footprint fills E courtyard, masses sculpted inside its edges."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
