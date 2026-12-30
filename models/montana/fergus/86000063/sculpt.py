#!/usr/bin/env python3
"""MANUAL bespoke model: Clark-Cardwell House (86000063), Lewistown.

Hand-sculpted from nomination physical description (inventory form in
.cache-nrhp-text) + Photos PDF pp.1,3 viewed (cache-first, no NPS
fetch), NOT the generic generator. No photo textures.
Evidence: 1.5-story cut/coursed sandstone residence, symmetrical roof
plan, central mass steep gable with gabled wall dormer centered on
each side, both ends full-width hipped shed roofs at first-floor
ceiling line -- NW (street) shed over open balconied porch on straight
4x4 posts, SE (alley) shed over wood-shingle 1-story portion,
composition shingles, narrow fascia/boxed cornice, ice-tong barge
boards, pent eave at main gable ends, gable ends + wall dormers wood
shingles (fish-scale under gables), dormer walls flared at base above
stone, 1/1 double-hung throughout, stepped double-hung windows in
west (SW) dormer, two brick chimneys (ridge SE of central mass +
through NE wall dormer), bases of upper windows cut into stone mass.
FOOTPRINT MISMATCH (major, flagged): matched Overture polygon is a
~94x92m diamond (block-scale), not this house. House sculpted at true
scale (~7.5m wide x ~11.8m long, ridge NW-SE per text) centered on
the polygon centroid; polygon axes are NW-SE/NE-SW, consistent with
street grid. Overture height 8.77m likewise block-scale, set aside:
eave 4.3m, ridge 7.6m, chimneys 8.5m by photo proportion.
Frame: U=NE, V=SE (ridge along V, NW porch at -V, SE shed at +V).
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
 {'gersId':'67446062-d961-41e6-bc69-90399d5e176b','version':2,
  'outline':[[-109.4275252,47.061039],[-109.4275939,47.0609931],[-109.427511,47.0609356],[-109.4274418,47.0609818],[-109.427157,47.0607839],[-109.4268679,47.0609771],[-109.4270562,47.0611079],[-109.4269685,47.0611664],[-109.4267717,47.0610297],[-109.4264289,47.0612587],[-109.4269461,47.061618],[-109.4276662,47.0611369],[-109.4275252,47.061039]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "86000063", "67446062-d961-41e6-bc69-90399d5e176b"
U = (0.7071, 0.7071); V = (0.7071, -0.7071)  # NE, SE
EAVE, RIDGE = 4.3, 7.6

def pt(u, v): return [U[0]*u + V[0]*v, U[1]*u + V[1]*v]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return pt(u0, v0), pt(u1, v1)
    def vol(u0, u1, v0, v1, h0, h1, mat="wall", top=False):
        ref = pt((u0+u1)/2, (v0+v1)/2)
        for a, b in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                     seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        if top:
            g.quad(mat, P(pt(u0, v0), h1), P(pt(u1, v0), h1),
                   P(pt(u1, v1), h1), P(pt(u0, v1), h1), u=3, v=3)
        return ref
    def win(u, v, du, dv, w, h0, h1, ref):
        a, b = seg(u-du*3, v-dv*3, u+du*3, v+dv*3)
        B.window(a, b, 0.5, w, h0, h1, ref=ref)
    def rq(mat, a, b, c, d):
        g.quad(mat, P(pt(a[0], a[1]), a[2]), P(pt(b[0], b[1]), b[2]),
               P(pt(c[0], c[1]), c[2]), P(pt(d[0], d[1]), d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(pt(a[0], a[1]), a[2]), P(pt(b[0], b[1]), b[2]),
                   P(pt(c[0], c[1]), c[2]))

    # central cut-stone mass
    refM = vol(-3.75, 3.75, -3.4, 3.4, 0, 4.05, "wall")
    # steep main gable, ridge along V; shingled gable ends + pent eaves
    rq("roof", (4.08, -3.95, EAVE), (4.08, 3.95, EAVE), (0, 3.95, RIDGE), (0, -3.95, RIDGE))
    rq("roof", (-4.08, 3.95, EAVE), (-4.08, -3.95, EAVE), (0, -3.95, RIDGE), (0, 3.95, RIDGE))
    for s in (-1, 1):
        tri("trim", (3.75, s*3.4, 4.05), (-3.75, s*3.4, 4.05), (0, s*3.4, RIDGE-0.15))
        # pent eave return at gable end
        rq("roof", (-4.08, s*3.95, EAVE), (4.08, s*3.95, EAVE),
           (3.75, s*3.4, 4.62), (-3.75, s*3.4, 4.62))
        win(0, s*3.4, 1, 0, 0.85, 4.75, 6.15, refM)  # gable-end 1/1
    # boxed cornice strips at eaves
    for s in (-1, 1):
        a, b = seg(s*3.75, -3.4, s*3.75, 3.4)
        B.strip(a, b, 3.92, 4.08, "trim", 0.12, refM)

    # gabled wall dormers NE (+U) and SW (-U), flared base, shingle walls
    for s in (1, -1):
        u_face = s*4.02
        vol(min(s*3.4, u_face), max(s*3.4, u_face), -1.75, 1.75, 3.35, 5.8, "trim")
        # flared skirt at base above stone
        rq("trim", (s*4.25, -1.85, 3.3), (s*4.25, 1.85, 3.3),
           (u_face, 1.6, 3.95), (u_face, -1.6, 3.95))
        # dormer gable roof, ridge along U, ice-tong barge suggestion
        rq("roof", (s*4.35, -2.1, 5.8), (s*2.2, -2.1, 5.8),
           (s*2.2, 0, 6.85), (s*4.35, 0, 6.85))
        rq("roof", (s*2.2, 2.1, 5.8), (s*4.35, 2.1, 5.8),
           (s*4.35, 0, 6.85), (s*2.2, 0, 6.85))
        tri("trim", (u_face, -1.75, 5.8), (u_face, 1.75, 5.8), (u_face, 0, 6.8))
        if s < 0:  # stepped double-hung pair, SW dormer (photo p.1)
            win(u_face, -0.78, 0, 1, 0.85, 3.55, 5.35, refM)
            win(u_face, 0.78, 0, 1, 0.85, 3.95, 5.7, refM)
        else:
            win(u_face, -0.78, 0, 1, 0.85, 3.8, 5.55, refM)
            win(u_face, 0.78, 0, 1, 0.85, 3.8, 5.55, refM)

    # NW open porch under full-width hipped shed, 4x4 posts, balcony rail
    vol(-3.75, 3.75, -5.95, -3.4, 0, 0.45, "roof", top=True)
    for (u, v) in [(-3.45, -5.65), (3.45, -5.65), (-1.15, -5.65), (1.15, -5.65)]:
        vol(u-0.14, u+0.14, v-0.14, v+0.14, 0.45, 2.95, "trim")
    rq("roof", (-4.05, -6.25, 3.05), (4.05, -6.25, 3.05), (3.75, -3.4, 3.8), (-3.75, -3.4, 3.8))
    tri("roof", (4.05, -6.25, 2.95), (3.75, -3.4, 2.95), (3.75, -3.4, 3.75))
    tri("roof", (-3.75, -3.4, 2.95), (-4.05, -6.25, 2.95), (-3.75, -3.4, 3.75))
    a, b = seg(-3.45, -5.65, 3.45, -5.65)
    B.strip(a, b, 1.35, 1.45, "trim", 0.0, pt(0, -4.6))  # porch rail
    # entry + window on NW stone wall under porch
    a, b = seg(-3.75, -3.4, 3.75, -3.4)
    B.door(a, b, 0.62, w=1.0, h0=0.45, h1=2.6, ref=refM)
    win(-1.9, -3.4, 1, 0, 0.9, 1.15, 2.7, refM)

    # SE 1-story wood-shingle portion under hipped shed (photo p.3)
    refS = vol(-3.5, 3.5, 3.4, 5.9, 0, 2.85, "trim")
    rq("roof", (3.85, 6.2, 2.95), (-3.85, 6.2, 2.95), (-3.75, 3.4, 3.75), (3.75, 3.4, 3.75))
    tri("roof", (3.5, 3.4, 2.95), (3.85, 6.2, 2.95), (3.75, 3.4, 3.75))
    tri("roof", (-3.85, 6.2, 2.95), (-3.5, 3.4, 2.95), (-3.75, 3.4, 3.75))
    a, b = seg(-3.5, 5.9, 3.5, 5.9)
    B.door(a, b, 0.38, w=0.95, h0=0.1, h1=2.35, ref=refS)
    win(1.9, 5.9, 1, 0, 0.85, 1.1, 2.5, refS)
    win(3.5, 4.65, 0, 1, 0.85, 1.1, 2.5, refS)
    win(-3.5, 4.65, 0, 1, 0.85, 1.1, 2.5, refS)

    # stone-mass ground windows SW/NE (bases cut into mass, photo p.1)
    for s in (-1, 1):
        for v in (-2.45, 2.45):
            win(s*3.75, v, 0, 1, 0.88, 1.05, 2.75, refM)
    # brick chimneys: ridge SE of central mass; through NE dormer
    vol(-0.38, 0.38, 2.25, 3.0, 6.4, 8.5, "wall")
    vol(-0.48, 0.48, 2.15, 3.1, 8.32, 8.52, "trim")
    vol(3.35, 4.05, 0.75, 1.45, 5.2, 7.3, "wall")
    vol(3.27, 4.13, 0.67, 1.53, 7.14, 7.32, "trim")
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("ashlar")  # cut/coursed sandstone
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Clark-Cardwell House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.72, 0.64, 0.52, 1],   # Lewistown sandstone
             "roofColor": [0.36, 0.34, 0.32, 1],   # composition shingle
             "accentColor": [0.16, 0.18, 0.20, 1],
             "eaveHeightM": EAVE, "totalHeightM": 8.52,
             "heightNote": "Manual model from nomination description+photos pp.1,3; FOOTPRINT MISMATCH major: matched polygon ~94x92m block-scale, house sculpted at true scale centered on centroid, ridge NW-SE; eave 4.3m ridge 7.6m by photo, Overture 8.77m set aside."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
