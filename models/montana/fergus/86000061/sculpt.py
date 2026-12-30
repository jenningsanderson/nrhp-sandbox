#!/usr/bin/env python3
"""MANUAL bespoke: Ayers House (86000061), Lewistown, 316 Eighth Ave. S.
Read inventory Physical Description + Photos PDF p.1 (SE front), p.3
(NW rear + NE gable), p.5 (SE front + NE gable end), cache-first.
1913 Wasmansdorff & Eastman, 1-1/2 story detached brick, English gable
with Swiss/German farmhouse + Stick details: steeply sloped gable roof
(wood shingle, metal ridge) with very large shed dormer on each
downslope, front entry SE right of centre with ridge offset, SW
downslope continuing over rear entrance projection at west corner,
projecting element across back (NW) under shed roof within gable end,
narrow beaded fascia, plumb-cut rafter tails, wide flat barge with
scalloped ends + plain knee braces, dormer walls wood shingle, upper
gable ends stucco with pseudo half-timber (SE) and tiny diamond
casements near both peaks, stucco slightly proud on modillion blocks,
two-colour brick: dark wainscot, corbel table at floor line, soldiers
at heads, quoins at jambs, rowlocks at sills, lighter common-bond red
brick above, soldier course at base, brick piers flank open entry
porch, 4/6 + 6/6 wood windows, 2 brick chimneys with corbel tables,
concrete substructure. Photo p.1: catslide front slope to low eave,
shed dormer with 6 lights centre-right, large window left of entry,
paired small windows right; p.3 rear dormer 8 lights, tall narrow rear
windows, chimney on ridge.
Footprint 15.3 (SE front) x 8.5, axis 45deg. Eave 3.0 front / ridge 7.7
photo-ratio (Overture 5.22 is neither); provisional match flagged."""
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
 {'gersId':'b65b830f-08f4-4a4d-9433-2fd1156861ac','version':2,
  'outline':[[-109.427377,47.06173],[-109.427298,47.061676],[-109.427155,47.061773],[-109.427235,47.061827],[-109.427377,47.06173]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000061", "b65b830f-08f4-4a4d-9433-2fd1156861ac"
ANG = math.radians(45)  # u NE along SE front, v NW (front -v)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)
    def box(mat, u, v, hc, su, sh, sv):
        p = T(u, v); g.box(mat, [p[0], hc, -p[1]], [su, sh, sv], yaw=-ANG)

    U0, U1, V0, V1 = -7.4, 7.4, -3.6, 3.9
    EAVE_F, EAVE_R, RIDGE, RV = 3.0, 3.5, 7.7, 0.55  # ridge offset toward rear
    walls(U0, U1, V0, V1, EAVE_R, "wall")
    centre(0, 0)
    for a, bb in [S(U0, V0, U1, V0), S(U1, V0, U1, V1), S(U1, V1, U0, V1), S(U0, V1, U0, V0)]:
        B.strip(a, bb, 0, 0.45, "roof", 0.07)       # concrete substructure
        B.strip(a, bb, 0.45, 1.05, "roof", 0.05)  # dark brick wainscot (dark accent)
        B.strip(a, bb, 1.05, 1.22, "trim", 0.10)    # corbel table at floor line
    # steep gable roof, ridge along u, catslide front, wide barge overhang
    ov = 0.65
    B.roof_quad("roof", (T(U0-ov, V0-ov), EAVE_F), (T(U1+ov, V0-ov), EAVE_F),
                (T(U1+ov, RV), RIDGE), (T(U0-ov, RV), RIDGE))
    B.roof_quad("roof", (T(U1+ov, V1+ov), EAVE_R), (T(U0-ov, V1+ov), EAVE_R),
                (T(U0-ov, RV), RIDGE), (T(U1+ov, RV), RIDGE))
    box("trim", 0, RV, RIDGE+0.04, 16.2, 0.1, 0.22)  # metal ridge
    # stucco gable ends proud of brick, half-timber, diamond peak window, braces
    for u in (U0, U1):
        g.triangle("trim", P(T(u, V0), EAVE_F), P(T(u, V1), EAVE_R), P(T(u, RV), RIDGE-0.08))
        centre(0, 0)
        a, bb = S(u, V1, u, V0) if u < 0 else S(u, V0, u, V1)
        # half-timber verticals + collar in gable
        for v in (-2.2, -0.6, 1.2, 2.8):
            t = (V1-v)/(V1-V0) if u < 0 else (v-V0)/(V1-V0)
            top = RIDGE - abs(v-RV)*1.05 - 0.5
            if top > 4.2:
                B.poly(a, bb, t, 0.16, [(-.5, 3.55), (.5, 3.55), (.5, top), (-.5, top)], "accent", 0.09)
        B.poly(a, bb, 0.5, 4.6, [(-.5, 5.15), (.5, 5.15), (.5, 5.32), (-.5, 5.32)], "accent", 0.09)
        # tiny diamond casement near peak
        t = (V1-RV)/(V1-V0) if u < 0 else (RV-V0)/(V1-V0)
        B.poly(a, bb, t, 0.62, [(0, 6.35), (.5, 6.72), (0, 7.09), (-.5, 6.72)], "accent", 0.10)
        B.rect(a, bb, t, 0.8, 5.35, 6.25, mullions=1)
        # knee braces under barge
        for v in (-3.1, 3.4):
            t = (V1-v)/(V1-V0) if u < 0 else (v-V0)/(V1-V0)
            B.poly(a, bb, t, 0.18, [(-.5, 2.35), (.5, 2.35), (.5, 3.45), (-.5, 3.45)], "trim", 0.55)
            B.poly(a, bb, t, 0.95, [(-.5, 2.35), (.5, 2.35), (.5, 2.52), (-.5, 2.52)], "trim", 0.55)
        # gable-end ground windows (p.3/p.5: 3 tall narrow)
        for v in (-2.0, 0.2, 2.4):
            t = (V1-v)/(V1-V0) if u < 0 else (v-V0)/(V1-V0)
            B.rect(a, bb, t, 0.72, 1.35, 2.85, mullions=1)
    # very large shed dormers, both slopes, shingle walls (trim)
    def shed_dormer(front, u0, u1, nwin):
        # face plane + shed roof back to ridge
        if front:
            vf, h0, h1 = -2.6, 4.2, 6.1
            walls(u0, u1, vf, 0.4, h1, "trim", h0-0.4)
            B.roof_quad("roof", (T(u0-0.3, vf-0.35), h1+0.12), (T(u1+0.3, vf-0.35), h1+0.12),
                        (T(u1+0.3, RV+0.2), RIDGE-0.15), (T(u0-0.3, RV+0.2), RIDGE-0.15))
            centre(0, 0); a, bb = S(u1, vf, u0, vf)
            for i in range(nwin):
                u = u0 + (i+0.5)*(u1-u0)/nwin
                B.rect(a, bb, (u1-u)/(u1-u0), 0.78, h0+0.25, h1-0.18, mullions=1)
        else:
            vf, h0, h1 = 2.9, 4.4, 6.25
            walls(u0, u1, 0.7, vf, h1, "trim", h0-0.4)
            B.roof_quad("roof", (T(u1+0.3, vf+0.35), h1+0.12), (T(u0-0.3, vf+0.35), h1+0.12),
                        (T(u0-0.3, RV-0.2), RIDGE-0.15), (T(u1+0.3, RV-0.2), RIDGE-0.15))
            centre(0, 0); a, bb = S(u0, vf, u1, vf)
            for i in range(nwin):
                u = u0 + (i+0.5)*(u1-u0)/nwin
                B.rect(a, bb, (u-u0)/(u1-u0), 0.68, h0+0.25, h1-0.18, mullions=1)
    shed_dormer(True, -1.2, 5.6, 6)
    shed_dormer(False, -4.6, 2.8, 8)
    # 2 corbelled brick chimneys
    for u in (-2.1, 4.4):
        box("wall", u, RV, 7.95, 0.85, 1.9, 0.85)
        box("trim", u, RV, 8.78, 1.05, 0.28, 1.05)
        box("accent", u, RV, 9.02, 0.55, 0.2, 0.55)
    # ---- SE front: entry right of centre, brick piers, open porch ----
    centre(0, 0); a, bb = S(U1, V0, U0, V0)
    def tf(u): return (U1-u)/(U1-U0)
    B.rect(a, bb, tf(-2.9), 2.1, 1.3, 2.75, mullions=2)     # large fixed window
    B.rect(a, bb, tf(-5.9), 0.8, 1.35, 2.8, mullions=1)
    for u in (5.3, 6.45):                                    # paired small windows right
        B.rect(a, bb, tf(u), 0.75, 1.85, 2.65, mullions=1)
    B.door(a, bb, tf(2.3), w=1.05, h0=0.75, h1=2.8, transom=False)
    B.steps(a, bb, tf(2.3), w=1.8, top=0.75, n=4)
    for u in (1.35, 3.25):                                   # brick piers flanking porch
        box("wall", u, V0-0.55, 1.45, 0.55, 2.9, 0.55)
        box("trim", u, V0-0.55, 2.95, 0.68, 0.18, 0.68)
    # ---- NW rear: projecting element, shed roof, tall windows, door ----
    walls(-6.9, 1.8, V1, V1+0.85, 2.95, "wall")
    B.roof_quad("roof", (T(2.1, V1+1.15), 3.05), (T(-7.2, V1+1.15), 3.05),
                (T(-7.2, V1-0.3), 3.85), (T(2.1, V1-0.3), 3.85))
    centre(0, 2); a, bb = S(-6.9, V1+0.85, 1.8, V1+0.85)
    for u in (-5.9, -4.4, -2.9, -1.4):
        B.rect(a, bb, (u+6.9)/8.7, 0.7, 1.3, 2.75, mullions=1)
        B.rect(a, bb, (u+6.9)/8.7, 0.65, 0.25, 0.95)
    B.door(a, bb, (0.9+6.9)/8.7, w=0.95, h0=0.6, h1=2.65, transom=False)
    B.steps(a, bb, (0.9+6.9)/8.7, w=1.5, top=0.6, n=3)
    centre(0, 0); a, bb = S(1.8, V1, U1, V1)  # rear wall east of projection
    for u in (3.6, 5.8):
        B.rect(a, bb, (u-1.8)/(U1-1.8), 0.85, 1.35, 2.85, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Ayers House", GERS, B,
        [0.55, 0.30, 0.24, 1], [0.30, 0.26, 0.24, 1], [0.16, 0.15, 0.16, 1],
        3.0, 9.12,
        "Manual bespoke inventory+Photos p.1/p.3/p.5: 1.5-story two-colour brick English gable, steep wood-shingle roof ridge offset, very large shed dormers both slopes (6 front/8 rear lights), stucco half-timber gable ends w/ diamond peak casements, wide barge+knee braces, dark wainscot/corbel table, entry SE right of centre w/ brick piers, rear NW shed-roof projection, 2 corbelled chimneys. Eave3.0/ridge7.7 photo-ratio; provisional match. No generator/photo textures.",
        texture="brick")
