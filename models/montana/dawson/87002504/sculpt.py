#!/usr/bin/env python3
"""MANUAL bespoke: Sacred Heart Church, Glendive (87002504).
Read inventory Physical Description + continuation (Section 7 equivalent)
and viewed Photos p.1 (looking NE: SW side + front + rear tower), p.3
(looking N: front), captions pp.2,4 (cache-first, no NPS fetch).
Evidence: large rectangular masonry/brick church, gable nave, diamond
asphalt shingle, extending eaves crown molding + modillions under rake/
eaves, front frieze; 3 front bays, 8 side bays; upper front centered
concrete semicircular arch enclosing circular stained-glass/rose window
w/ concrete surround + alternating polychrome headers, flanked pilasters,
small brick arches w/ concrete bases in triangular arrangement above;
large entablature (concrete molding, patterned brick/concrete frieze,
relief architrave) separating halves; lower two large tiered/corbelled
pilasters each side of doors + center brick pilaster between two sets of
double doors, decorative capitals, concrete arches + polychrome headers +
circles (glass/flower relief) above doors, thick paneled hardwood doors
w/ cross ornament; front side windows stretcher-header arches, concrete/
patterned sides, stained glass; wide concrete steps, brick railings
concrete tops, corner pillars, iron lamp standards glass globes; side
arched stained glass, concrete watertable, wood basement windows below;
side tower pyramidal hip roof, extending eaves exposed rafters, two bays
louvered panels, diamond polychrome detail below, thick concrete belt
course, brick detail below; crosses at gable ridge ends + tower top;
blind arcade corbelling under bracketed eaves; polychromatic brick.
Footprint Overture/OSM w334749698 rectangle local u=NE across front,
v=NW to rear (rot 57.5deg): u -7.22..7.22, v -17.48..17.49. Front v=-17.48
(SE, faces S per caption), tower in SW rear corner within rectangle
(u -7.22..-3.0, v 13.3..17.49; no tower protrusion in footprint, flagged).
Overture ML height 3.41m is not the building; eave 7.6, ridge 11.0,
tower hip 12.9, cross 13.7 by photo proportion vs 14.44m front width."""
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
 {'gersId':'d494fa5d-a125-485b-8847-f46ad7614ecc','version':2,
  'outline':[[-104.7144257,47.10766],[-104.7148162,47.1078285],[-104.7149173,47.1077201],[-104.7145267,47.1075515],[-104.7144257,47.10766]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87002504", "d494fa5d-a125-485b-8847-f46ad7614ecc"
ANG = math.radians(57.5); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
U0, U1, V0, V1 = -7.22, 7.22, -17.48, 17.49
EAVE, RIDGE = 7.60, 11.00

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def C(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-ANG)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]), P(T(c[0], c[1]), c[2]))
    def cross(u, v, h, s=0.85):
        box("trim", u-0.055, u+0.055, v-0.055, v+0.055, h, h+s)
        box("trim", u-0.30, u+0.30, v-0.055, v+0.055, h+s*0.62, h+s*0.62+0.11)
    C(0, 0)
    E = {"S": seg(U0, V0, U1, V0), "E": seg(U1, V0, U1, V1),
         "N": seg(U1, V1, U0, V1), "W": seg(U0, V1, U0, V0)}
    for s in "SENW":
        B.wall(*E[s], EAVE, "wall", 0.0)
        B.strip(*E[s], 0, 1.05, "trim", 0.10)           # concrete watertable/basement
        B.strip(*E[s], 1.05, 1.28, "trim", 0.17)
        B.strip(*E[s], EAVE-0.55, EAVE-0.15, "wall", 0.18)  # blind arcade corbel band
        B.strip(*E[s], EAVE-0.15, EAVE+0.08, "trim", 0.28)  # bracketed eave/frieze
    # blind arcade small arches on front + sides under eaves
    for s, n in [("S", 13), ("W", 30), ("E", 30)]:
        for i in range(n):
            B.disc(*E[s], (i+0.5)/n, 0.34, EAVE-0.35, "trim", 0.21, seg=8)
    # nave gable roof (ridge along v), stops at tower v=13.3
    quad("roof", (U0-0.45, V0-0.45, EAVE+0.05), (U0-0.45, 13.75, EAVE+0.05), (0, 13.75, RIDGE), (0, V0-0.45, RIDGE))
    quad("roof", (U1+0.45, 13.75, EAVE+0.05), (U1+0.45, V0-0.45, EAVE+0.05), (0, V0-0.45, RIDGE), (0, 13.75, RIDGE))
    tri("wall", (U0, V0, EAVE), (U1, V0, EAVE), (0, V0, RIDGE))          # front gable
    tri("wall", (U1, 13.3, EAVE), (U0, 13.3, EAVE), (0, 13.3, RIDGE))    # rear gable (partly tower)
    # rake modillions front
    C(0, 0)
    for side in (-1, 1):
        for i in range(7):
            u = side*(6.6-i*0.95); h = EAVE+0.25+i*0.47
            B.poly(*E["S"], (u-U0)/(U1-U0), 0.30, [(-.5, h), (.5, h), (.5, h+0.30), (-.5, h+0.30)], "trim", 0.16)
    cross(0, V0-0.1, RIDGE-0.05, 1.0); cross(0, 13.3, RIDGE-0.05, 0.8)
    # --- tower SW rear corner ---
    TU0, TU1, TV0, TV1, TH = U0, -2.60, 13.3, V1, 10.85
    C((TU0+TU1)/2, (TV0+TV1)/2)
    TW = {"S": seg(TU0, TV0, TU1, TV0), "W": seg(TU0, TV1, TU0, TV0),
          "N": seg(TU1, TV1, TU0, TV1), "E": seg(TU1, TV0, TU1, TV1)}
    for s in "SWNE":
        B.wall(*TW[s], TH, "wall", EAVE-1.2)            # upper stage above nave wall
        B.strip(*TW[s], 6.55, 6.95, "trim", 0.20)       # thick concrete belt course
        B.strip(*TW[s], TH-0.28, TH, "trim", 0.26)      # extending eave
    # louvered bays W + S faces, diamond polychrome below
    for face, v0, v1 in [(TW["W"], TV1, TV0), (TW["S"], TU0, TU1)]:
        for t in (0.30, 0.70):
            B.arch(*face, t, 0.85, 8.15, 10.05, "accent")
            for k in range(4):
                B.poly(*face, t, 0.80, [(-.5, 8.45+k*0.38), (.5, 8.45+k*0.38), (.5, 8.58+k*0.38), (-.5, 8.58+k*0.38)], "trim", 0.11)
            B.disc(*face, t, 0.62, 7.45, "trim", 0.10, seg=4)  # diamond detail
    B.door(*TW["W"], 0.5, w=1.05, h0=0.10, h1=2.65, transom=False)  # tower door (photo p.1)
    # pyramidal hip roof + cross
    apex = ((TU0+TU1)/2, (TV0+TV1)/2, 12.90)
    for a, b in [((TU0-0.4, TV0-0.4), (TU1+0.4, TV0-0.4)), ((TU1+0.4, TV0-0.4), (TU1+0.4, TV1+0.4)),
                 ((TU1+0.4, TV1+0.4), (TU0-0.4, TV1+0.4)), ((TU0-0.4, TV1+0.4), (TU0-0.4, TV0-0.4))]:
        tri("roof", (a[0], a[1], TH), (b[0], b[1], TH), apex)
    cross(apex[0], apex[1], 12.82, 0.9)
    # --- front facade ---
    C(0, 0); F = E["S"]
    def ft(u): return (u-U0)/(U1-U0)
    B.strip(*F, 5.55, 6.15, "trim", 0.24)               # entablature
    B.strip(*F, 5.85, 6.02, "wall", 0.30)               # patterned frieze
    for i in range(18):
        B.disc(*F, (i+0.5)/18, 0.30, 5.93, "trim", 0.33, seg=8)
    # pilasters: tiered pairs flanking + center
    for u in (-5.95, -4.55, 0.0, 4.55, 5.95):
        B.poly(*F, ft(u), 0.72, [(-.5, 1.05), (.5, 1.05), (.5, 5.55), (-.5, 5.55)], "wall", 0.20)
        B.poly(*F, ft(u), 0.92, [(-.5, 5.18), (.5, 5.18), (.5, 5.55), (-.5, 5.55)], "trim", 0.26)  # capital
        B.poly(*F, ft(u), 0.92, [(-.5, 1.05), (.5, 1.05), (.5, 1.45), (-.5, 1.45)], "trim", 0.26)
    for u in (-5.25, 5.25):                             # upper pilasters flanking arch
        B.poly(*F, ft(u), 0.65, [(-.5, 6.15), (.5, 6.15), (.5, 8.55), (-.5, 8.55)], "wall", 0.18)
    # double doors x2 w/ arched transom circles + relief circles above
    for u in (-1.72, 1.72):
        B.door(*F, ft(u), w=2.05, h0=1.02, h1=4.05, double=True, transom=False)
        B.arch(*F, ft(u), 2.05, 4.05, 5.05, "accent")
        B.disc(*F, ft(u), 0.62, 4.62, "trim", 0.12)
        B.disc(*F, ft(u), 0.95, 5.32, "trim", 0.28)     # relief circle on entablature zone
        for du in (-0.5, 0.5):                          # cross ornament on leaves
            B.poly(*F, ft(u+du), 0.10, [(-.5, 2.15), (.5, 2.15), (.5, 3.15), (-.5, 3.15)], "trim", 0.11)
            B.poly(*F, ft(u+du), 0.52, [(-.5, 2.72), (.5, 2.72), (.5, 2.84), (-.5, 2.84)], "trim", 0.11)
    for u in (-6.50, 6.50):                             # front side arched windows
        B.arch(*F, ft(u), 0.95, 2.35, 4.55, "accent")
    # semicircular arch + rose window
    B.disc(*F, 0.5, 5.0, 8.65, "trim", 0.10, seg=24)
    B.disc(*F, 0.5, 4.55, 8.65, "wall", 0.13, seg=24)
    B.disc(*F, 0.5, 3.05, 8.55, "trim", 0.16, seg=24)
    B.disc(*F, 0.5, 2.70, 8.55, "accent", 0.19, seg=24)
    for k in range(6):                                  # rose spokes
        a = k*math.pi/3
        B.poly(*F, 0.5, 2.55, [(-0.5*math.cos(a), 8.55-1.24*math.sin(a)), (0.5*math.cos(a), 8.55+1.24*math.sin(a)),
                               (0.5*math.cos(a), 8.62+1.24*math.sin(a)), (-0.5*math.cos(a), 8.62-1.24*math.sin(a))], "trim", 0.22)
    # small brick arches triangular arrangement above arch
    for row, (h, us) in enumerate([(9.85, (-1.8, -0.9, 0, 0.9, 1.8)), (10.35, (-0.9, 0, 0.9))]):
        for u in us:
            B.arch(*F, ft(u), 0.42, h-0.35, h+0.25, "trim")
    # steps + brick cheeks + lamp globes
    B.steps(*seg(-3.55, V0, 3.55, V0), 0.5, w=7.1, top=1.02, n=5)
    for u in (-3.95, 3.95):
        box("wall", u-0.42, u+0.42, V0-2.15, V0+0.1, 0, 1.45)
        box("trim", u-0.52, u+0.52, V0-2.25, V0+0.1, 1.45, 1.62)
        p = T(u, V0-1.75); g.cylinder("accent", [p[0], 1.62, -p[1]], 0.055, 1.55, segments=8)
        g.cylinder("trim", [p[0], 3.17, -p[1]], 0.20, 0.34, segments=10, radius_top=0.05)
    # --- sides: 8 bays (front door bay + 7 arched), basement windows ---
    for face, v0, v1 in [(E["W"], V1, V0), (E["E"], V0, V1)]:
        for i in range(7):
            v = -10.6 + i*3.85
            B.arch(*face, (v-v0)/(v1-v0), 1.25, 2.55, 5.95, "accent")
            B.rect(*face, (v-v0)/(v1-v0), 0.95, 0.28, 0.92, "accent", True, 0)
        B.door(*face, (-14.6-v0)/(v1-v0), w=1.0, h0=0.85, h1=3.05, transom=False)
        B.arch(*face, (-14.6-v0)/(v1-v0), 0.80, 3.65, 4.95, "accent")
    # rear wall: 2 arched + door (inferred, unseen)
    C(0, 0)
    for u in (1.8, 5.2):
        B.arch(*E["N"], (u-U1)/(U0-U1), 1.0, 2.55, 5.95, "accent")
    return B

def main():
    B = build()
    write_model(REF, "Sacred Heart Church", GERS, B,
                [0.56, 0.34, 0.25, 1], [0.46, 0.45, 0.43, 1], [0.17, 0.17, 0.19, 1],
                EAVE, 13.72,
                "Manual bespoke from inventory Physical Description+continuation and Photos pp.1,3 viewed; "
                "eave 7.6m ridge 11.0m tower 12.9m cross 13.72m photo proportion (Overture ML 3.41m rejected). "
                "Tower within footprint rectangle SW rear corner, flagged. No generic generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()
