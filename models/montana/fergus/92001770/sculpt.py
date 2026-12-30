#!/usr/bin/env python3
"""MANUAL bespoke: Anderson House (92001770), Lewistown, 1015 W. Watson.
Read nomination Section 7 + Photos PDF p.1 (NW front) and p.3 (SW side),
cache-first, no NPS fetch.
1914 American Four-Square, 2-story coursed random cut sandstone (broken
range ashlar, pitched faces, smear mortar), concrete full basement,
nearly full-width 1-story enclosed NW porch (wood frame, hipped roof,
4 square columns at corners + flanking centre door/sidelights, wood
siding below sill height, narrow-wide-narrow glazing with diamond-
pattern casement lights, 5 steps to centre entry), deeply recessed
2/2 windows replaced by diamond casements, concrete lintels/sills,
fixed shutters, entry elevation 2 symmetric 2nd-floor windows, SW
elevation 3 second-story + 1 first-floor near north end + larger fixed
unit near south end. Original hipped roof replaced (fire) by taller
gable roof with projecting gabled dormers, wood-shake look; photo p.1
gable clad in horizontal siding with shuttered window, p.3 SW dormer.
Footprint 9.7 wide (NW) x 11.8 deep incl. porch, axis 45deg; main stone
block inset behind porch. Overture height 4.78m is below 2-story stone
eave in photos -- eave 6.0 / ridge 9.3 by photo ratio, flagged."""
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
 {'gersId':'0e6eece9-e5dc-48d1-a3a2-aeaef56370d6','version':2,
  'outline':[[-109.432289,47.058864],[-109.432199,47.058926],[-109.432309,47.059001],[-109.432399,47.058939],[-109.432289,47.058864]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001770", "0e6eece9-e5dc-48d1-a3a2-aeaef56370d6"
ANG = math.radians(45)  # u NE along NW front, v NW (front +v)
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
    def diamond(a, bb, t, w, h0, h1):
        # superimposed diamond muntin: two diagonal trim strips
        for sgn in (1, -1):
            B.poly(a, bb, t, w, [(-.5, h0 if sgn > 0 else h1), (-.44, h0 if sgn > 0 else h1),
                                 (.5, h1 if sgn > 0 else h0), (.44, h1 if sgn > 0 else h0)], "trim", 0.10)
    def dwin(a, bb, t, w, h0, h1, shutters=False):
        B.rect(a, bb, t, w, h0, h1, mullions=1)
        diamond(a, bb, t, w, h0, h1)
        if shutters:
            n, L = B.outward(a, bb)
            for s in (-1, 1):
                B.poly(a, bb, t + s*(w/2+0.24)/L, 0.42,
                       [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.06)

    U0, U1, V0, V1 = -4.7, 4.7, -5.7, 3.3   # main stone block
    EAVE, RIDGE = 6.3, 9.5
    walls(U0, U1, V0, V1, EAVE, "wall")
    centre(0, -1.2)
    for a, bb in [S(U0, V0, U1, V0), S(U1, V0, U1, V1), S(U1, V1, U0, V1), S(U0, V1, U0, V0)]:
        B.strip(a, bb, 0, 0.55, "roof", 0.07)          # concrete basement
        B.strip(a, bb, EAVE-0.28, EAVE, "trim", 0.12)  # eave band
    # taller replacement gable roof, ridge along v, wide overhang (p.3)
    ov = 0.55
    B.roof_quad("roof", (T(U0-ov, V0-ov), EAVE), (T(U0-ov, V1+ov), EAVE),
                (T(0, V1+ov), RIDGE), (T(0, V0-ov), RIDGE))
    B.roof_quad("roof", (T(U1+ov, V1+ov), EAVE), (T(U1+ov, V0-ov), EAVE),
                (T(0, V0-ov), RIDGE), (T(0, V1+ov), RIDGE))
    # gable ends: front horizontal siding (trim), rear siding too
    for v in (V1, V0):
        g.triangle("trim", P(T(U0, v), EAVE), P(T(U1, v), EAVE), P(T(0, v), RIDGE-0.05))
    box("wall", 0, -3.6, 9.35, 0.75, 1.7, 0.75)        # chimney near rear ridge (p.3)
    box("trim", 0, -3.6, 10.28, 0.95, 0.22, 0.95)
    # gabled dormers both slopes (p.1 NE, p.3 SW), siding cheeks/front
    for sgn in (-1, 1):
        uc = sgn*2.75; vc = -0.6
        walls(min(uc, uc+sgn*1.7), max(uc, uc+sgn*1.7), vc-1.1, vc+1.1, 7.7, "trim", 5.2)
        # dormer gable roof, ridge along u
        B.roof_quad("roof", (T(uc+sgn*1.85, vc-1.35), 7.7), (T(uc+sgn*1.85, vc), 8.65),
                    (T(uc-sgn*0.3, vc), 8.65), (T(uc-sgn*0.3, vc-1.35), 7.55)) if sgn < 0 else \
        B.roof_quad("roof", (T(uc+sgn*1.85, vc), 8.55), (T(uc+sgn*1.85, vc-1.35), 7.55),
                    (T(uc-sgn*0.3, vc-1.35), 7.55), (T(uc-sgn*0.3, vc), 8.65))
        B.roof_quad("roof", (T(uc+sgn*1.85, vc+1.35), 7.55), (T(uc-sgn*0.3, vc+1.35), 7.55),
                    (T(uc-sgn*0.3, vc), 8.65), (T(uc+sgn*1.85, vc), 8.55)) if sgn < 0 else \
        B.roof_quad("roof", (T(uc-sgn*0.3, vc+1.35), 7.55), (T(uc+sgn*1.85, vc+1.35), 7.55),
                    (T(uc+sgn*1.85, vc), 8.55), (T(uc-sgn*0.3, vc), 8.65))
        centre(0, vc); a, bb = S(uc+sgn*1.7, vc-1.1, uc+sgn*1.7, vc+1.1)
        if sgn > 0: a, bb = bb, a
        g.triangle("trim", P(T(uc+sgn*1.7, vc-1.1), 7.7), P(T(uc+sgn*1.7, vc+1.1), 7.7),
                   P(T(uc+sgn*1.7, vc), 8.6))
        for dv in (-0.45, 0.45):
            B.rect(a, bb, (dv+1.1)/2.2 if sgn < 0 else (1.1-dv)/2.2, 0.75, 6.35, 7.5, mullions=1)

    # ---- enclosed NW porch: siding below sill, diamond glazing ----
    PU0, PU1, PV0, PV1 = -4.65, 4.65, V1, 5.75
    walls(PU0, PU1, PV0, PV1, 2.95, "trim")
    centre(0, 4.5); a, bb = S(PU0, PV1, PU1, PV1)
    B.strip(a, bb, 0, 0.5, "roof", 0.06)
    # hipped porch roof
    B.hip(0, 0, 0, 0, 0, 0, 0) if False else None
    for (p1, p2, p3, p4) in [
            ((PU0-0.3, PV1+0.3, 3.0), (PU1+0.3, PV1+0.3, 3.0), (PU1-1.1, PV0+0.9, 3.85), (PU0+1.1, PV0+0.9, 3.85)),
            ((PU0-0.3, PV0, 3.0), (PU0-0.3, PV1+0.3, 3.0), (PU0+1.1, PV0+0.9, 3.85), (PU0+1.1, PV0, 3.85)),
            ((PU1+0.3, PV1+0.3, 3.0), (PU1+0.3, PV0, 3.0), (PU1-1.1, PV0, 3.85), (PU1-1.1, PV0+0.9, 3.85))]:
        B.roof_quad("roof", (T(p1[0], p1[1]), p1[2]), (T(p2[0], p2[1]), p2[2]),
                    (T(p3[0], p3[1]), p3[2]), (T(p4[0], p4[1]), p4[2]))
    box("roof", 0, PV0+0.45, 3.82, 7.1, 0.12, 0.95)
    # front glazing narrow-wide-narrow each side of centre door
    centre(0, 4.5); a, bb = S(PU0, PV1, PU1, PV1)
    B.door(a, bb, 0.5, w=1.05, h0=0.85, h1=2.75, transom=False)
    B.steps(a, bb, 0.5, w=1.9, top=0.85, n=5)
    for sgn in (-1, 1):
        for du, w in [(1.15, 0.55), (2.35, 1.55), (3.75, 0.7)]:
            dwin(a, bb, (sgn*du-PU0)/(PU1-PU0), w, 1.25, 2.75)
    for u in (PU0+0.18, -0.85, 0.85, PU1-0.18):  # 4 square columns
        p = T(u, PV1+0.05); B.column(p[0], p[1], 0.5, 3.0, r=0.13, square=True)
    for sgn in (-1, 1):  # porch side glazing
        centre(0, 4.5)
        a, bb = S(sgn*4.65, PV0, sgn*4.65, PV1) if sgn > 0 else S(-4.65, PV1, -4.65, PV0)
        dwin(a, bb, 0.5, 1.35, 1.25, 2.75)
    # ---- stone fenestration ----
    centre(0, -1.2); a, bb = S(U1, V1, U0, V1)  # NW front above porch
    for u in (-2.4, 2.4):
        dwin(a, bb, (U1-u)/(U1-U0), 0.95, 3.95, 5.55, shutters=True)
    # gable window, shuttered, slightly right of centre (p.1)
    dwin(a, bb, (U1-0.55)/(U1-U0), 1.25, 6.85, 8.05, shutters=True)
    centre(0, -1.2); a, bb = S(U0, V1, U0, V0)  # SW: 3 upper, 1 lower N, fixed S
    for v in (1.9, -0.9, -3.7):
        dwin(a, bb, (V1-v)/(V1-V0), 0.95, 3.95, 5.55, shutters=True)
    dwin(a, bb, (V1-1.9)/(V1-V0), 0.95, 1.35, 2.95)
    B.rect(a, bb, (V1+3.9)/(V1-V0), 1.5, 1.2, 2.9, mullions=2)
    B.rect(a, bb, (V1+0.6)/(V1-V0), 1.1, 0.15, 1.05)  # basement opening (p.3)
    centre(0, -1.2); a, bb = S(U1, V0, U1, V1)  # NE inferred mirror
    for v in (1.9, -0.9, -3.7):
        dwin(a, bb, (v-V0)/(V1-V0), 0.95, 3.95, 5.55, shutters=True)
    for v in (0.6, -2.6):
        dwin(a, bb, (v-V0)/(V1-V0), 0.95, 1.35, 2.95)
    centre(0, -1.2); a, bb = S(U0, V0, U1, V0)  # SE rear inferred
    for u in (-2.4, 2.4):
        dwin(a, bb, (u-U0)/(U1-U0), 0.95, 3.95, 5.55, shutters=True)
    dwin(a, bb, ( -2.4-U0)/(U1-U0), 0.95, 1.35, 2.95)
    B.door(a, bb, (1.6-U0)/(U1-U0), w=1.0, h0=0.55, h1=2.6, transom=False)
    B.steps(a, bb, (1.6-U0)/(U1-U0), w=1.6, top=0.55, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Anderson House", GERS, B,
        [0.74, 0.63, 0.47, 1], [0.37, 0.32, 0.28, 1], [0.15, 0.18, 0.20, 1],
        6.3, 10.39,
        "Manual bespoke Section7+Photos p.1/p.3: 2-story cut sandstone Four-Square, enclosed NW porch w/ hipped roof, square columns, narrow-wide-narrow diamond glazing, centre door+5 steps, 2 symmetric front upper windows w/ shutters, SW 3 upper, taller replacement gable roof (fire) w/ gabled dormers both slopes, siding gables. Overture height 4.78 below photo eave; eave6.3/ridge9.5 photo-ratio. No generator/photo textures.",
        texture="stone")
