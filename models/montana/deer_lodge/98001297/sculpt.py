#!/usr/bin/env python3
"""MANUAL bespoke: Zion Swedish Evangelical Lutheran Church (98001297), Anaconda, 1904.
Read S7 + Photos p.1 (caption p.2). Evidence: one-story brick gable-front church,
rectangular plan, 3 bays wide x 5 bays long, granite foundation parged concrete,
daylight basement, wood shingle roof/gable ends, EAST facade central three-stage
rectangular tower+steeple, tented steeple w/ ball finial, lower two stages wood
shingle siding, first stage 3 gothic double-hung windows palladian-like (center
larger, stained), lantern paired gothic louver openings each face, main entrance
recessed gothic arch, concrete stairs, pair 5-panel doors, projecting gothic
pediment above door, flanking single pent-roofed bays w/ gothic stained window,
header courses, corbeled brick pilasters crown corners + separate south bays,
south 5 lancet stained windows + square basement window below each + west-end
door, west semi-circular gable window w/ pent roof + shingle siding, 2 central
half-lancet windows, doors. North elevation not described: mirrored 5 lancets
(inference, flagged in review).
Footprint: rotated rectangle 22.1 x 10.1 m fits nave; tower protrudes 0.6 m east
of polygon (photo pent bays recessed behind tower face).
Heights: Overture eave 5.44 m kept; ridge 8.7, lantern top 10.0, spire+finial
13.43 m (manifest total, photo proportion). Local u west->east along nave,
v south->north."""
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'874b2e14-968a-4a99-ada8-2c1ea769399b','version':4,
  'outline':[[-112.950542,46.124839],[-112.950264,46.124792],[-112.950233,46.124881],[-112.950511,46.124928],[-112.950542,46.124839]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "98001297", "874b2e14-968a-4a99-ada8-2c1ea769399b"
EU = (0.972, -0.236); EV = (0.236, 0.972)   # u east-ish, v north-ish
EAVE, RIDGE = 5.44, 8.7
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V = -11.05, 11.05, 5.05
    faces = {"s": S(U0, -V, U1, -V), "e": S(U1, -V, U1, V),
             "n": S(U1, V, U0, V), "w": S(U0, V, U0, -V)}
    B.c = (0, 0)
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.07)          # granite foundation
        B.strip(seg[0], seg[1], EAVE - 0.42, EAVE - 0.18, "wall", 0.13)  # header course
        B.strip(seg[0], seg[1], EAVE - 0.18, EAVE, "trim", 0.16)
    # gable roof, ridge along u; shingle gable triangles E/W
    for sgn in (-1, 1):
        g.quad("roof", P(T(U0 - 0.35, sgn * (V + 0.35)), EAVE),
               P(T(U1 + 0.35, sgn * (V + 0.35)), EAVE),
               P(T(U1 + 0.35, 0), RIDGE), P(T(U0 - 0.35, 0), RIDGE), u=8, v=3)
    for u in (U0, U1):
        g.triangle("roof", P(T(u, -V), EAVE), P(T(u, V), EAVE), P(T(u, 0), RIDGE))
    # corbeled pilasters: corners + between south/north bays
    for name in ("s", "n"):
        seg = faces[name]
        for i in range(6):
            t = 0.035 + i * 0.186
            B.rect(seg[0], seg[1], t, 0.55, 0.85, EAVE - 0.42, mat="wall", trim=False, mullions=0)
            B.rect(seg[0], seg[1], t, 0.72, EAVE - 0.95, EAVE - 0.42, mat="wall", trim=False, mullions=0)
    # south + north: 5 lancet stained windows, basement squares below
    for name in ("s", "n"):
        seg = faces[name]
        for i in range(5):
            t = 0.128 + i * 0.186
            B.gothic(seg[0], seg[1], t, 1.05, 1.9, 4.85)
            B.rect(seg[0], seg[1], t, 0.85, 0.18, 0.78, mullions=0)
    # south west-end door (slightly below window level)
    B.door(faces["s"][0], faces["s"][1], 0.045, w=1.0, h0=0.35, h1=2.45, transom=False)
    B.steps(faces["s"][0], faces["s"][1], 0.045, w=1.6, top=0.35, n=2)
    # west elevation: semicircular gable window, pent strip, half-lancets, door
    w = faces["w"]
    B.disc(w[0], w[1], 0.5, 1.5, 6.9, "accent", 0.08, ring=True)
    B.strip(w[0], w[1], 6.05, 6.25, "roof", 0.35)               # pent roof over gable
    for t in (0.38, 0.62):
        B.gothic(w[0], w[1], t, 0.85, 2.1, 4.5)
    B.door(w[0], w[1], 0.88, w=1.0, h0=0.4, h1=2.55, transom=False)
    B.steps(w[0], w[1], 0.88, w=1.6, top=0.4, n=2)
    # --- east tower, three stages ---
    TU0, TU1, TV = 9.35, 11.65, 1.68
    tc = T((TU0 + TU1) / 2, 0); B.c = (tc[0], tc[1])
    tfaces = {"s": S(TU0, -TV, TU1, -TV), "e": S(TU1, -TV, TU1, TV),
              "n": S(TU1, TV, TU0, TV), "w": S(TU0, TV, TU0, -TV)}
    for seg in tfaces.values():
        B.wall(seg[0], seg[1], 5.9, "wall", 0, 0)               # brick stage 1
        B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.07)
        B.wall(seg[0], seg[1], 8.55, "roof", 5.9, 0.04)         # shingle stage 2
        B.strip(seg[0], seg[1], 5.72, 5.95, "trim", 0.16)
        B.wall(seg[0], seg[1], 10.55, "roof", 8.55, 0.0)         # lantern
        B.strip(seg[0], seg[1], 8.38, 8.6, "trim", 0.18)
        B.strip(seg[0], seg[1], 10.4, 10.6, "trim", 0.2)
    e = tfaces["e"]
    # entry: recessed gothic arch, paired doors, pediment, concrete stairs
    B.gothic(e[0], e[1], 0.5, 1.9, 0.75, 3.6, mat="accent")
    B.door(e[0], e[1], 0.5, w=1.55, h0=0.78, h1=3.05, double=True, transom=False)
    B.poly(e[0], e[1], 0.5, 2.3, [(-0.5, 3.68), (0.5, 3.68), (0, 4.25)], "wall", 0.16)
    B.steps(e[0], e[1], 0.5, w=2.6, top=0.75, n=4)
    # stage-2 palladian trio east (center larger); single gothic N/S
    B.gothic(e[0], e[1], 0.5, 0.95, 6.2, 8.3)
    for t in (0.18, 0.82):
        B.gothic(e[0], e[1], t, 0.58, 6.4, 8.1)
    for name in ("s", "n"):
        seg = tfaces[name]
        B.gothic(seg[0], seg[1], 0.62, 0.8, 6.25, 8.25)
        # lantern paired louvers each face
        for t in (0.36, 0.64):
            B.gothic(seg[0], seg[1], t, 0.55, 8.85, 10.3, mat="accent")
    for t in (0.36, 0.64):
        B.gothic(e[0], e[1], t, 0.55, 8.85, 10.3, mat="accent")
    # tented spire (pyramid) + ball finial
    corners = [T(TU0 - 0.15, -TV - 0.15), T(TU1 + 0.15, -TV - 0.15),
               T(TU1 + 0.15, TV + 0.15), T(TU0 - 0.15, TV + 0.15)]
    apex = T((TU0 + TU1) / 2, 0)
    for i in range(4):
        g.triangle("roof", P(corners[i], 10.55), P(corners[(i + 1) % 4], 10.55),
                   P(apex, 13.05))
    B.column(apex[0], apex[1], 13.0, 13.28, r=0.05, mat="trim")
    g.cylinder("trim", [apex[0], 13.22, -apex[1]], 0.17, 0.21, segments=10)
    # flanking pent-roofed bays east + gothic window each
    B.c = (0, 0)
    for sgn in (-1, 1):
        v0, v1 = (TV, V) if sgn > 0 else (-V, -TV)
        g.quad("roof", P(T(U1 + 0.3, v0), 4.55), P(T(U1 + 0.3, v1), 4.55),
               P(T(U1 - 1.1, v1), 5.5), P(T(U1 - 1.1, v0), 5.5), u=2, v=1)
        t = (abs((v0 + v1) / 2) / V) * 0.5 + (0.5 if sgn > 0 else 0.0)
        # east face runs v=-V..V as t 0..1
        B.gothic(faces["e"][0], faces["e"][1], ((v0 + v1) / 2 + V) / (2 * V),
                 1.0, 1.95, 4.35)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Zion Swedish Evangelical Lutheran Church", GERS, B,
                [0.56, 0.32, 0.26, 1], [0.34, 0.30, 0.28, 1], [0.20, 0.24, 0.38, 1],
                EAVE, 13.43,
                "Manual bespoke from S7+Photos p.1 viewed. Brick gable-front nave eave 5.44m "
                "(Overture), ridge 8.7, east 3-stage tower, shingle stages, lantern louvers, "
                "tented spire+ball finial 13.43m, pent bays, 5 lancets/side, corbeled pilasters. "
                "North lancets mirrored (not described). No generator, no photo textures.",
                texture="brick")
