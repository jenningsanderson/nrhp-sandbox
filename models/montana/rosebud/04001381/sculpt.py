#!/usr/bin/env python3
"""MANUAL bespoke: Howard School (04001381), Old Highway 10, Forsyth vic.,
1905 + 1916 north addition. Read Section 7 + continuation + Photos
pp.1,3,5,7,9 (captions 2,4,6,8,10; interiors pp.11-16 and well house
p.17 also viewed - well house/outhouses are separate contributing
buildings outside this footprint, not modeled).
Evidence: large rectangular two-story white clapboard wood-frame school,
poured concrete foundation, hipped wood-shingle roof, boxed cornice
slight overhang, brick chimney piercing north slope. Front (south):
one-story open porch, hipped roof, boxed cornice, four squared columns
wider at bottom, raised concrete pad, two centered concrete steps;
paired centered multi-paneled wooden doors flanked by single 2/2 windows;
second story single 2/2 flanking centered pair of smaller 2/2, wooden
HOWARD SCHOOL placard beneath pair; large gabled dormer/bell tower
protruding from south slope slightly beyond facade plane on wooden
brackets below eave, gable-end returns, 1-light windows S/W/E (1985),
tall lightning rod from dormer ridge. West: 4 openings southern 2/3
(southernmost infilled cedar), pair 1/1 northern third; second-story
openings covered cedar lap 1986, outlines/frames visible. East mirrors
west, southernmost window retained, paneled door north end. North rear:
tripled 1/1 west side + single 1/1 east half, second story infilled.
Local frame from Overture footprint (OSM, named Howard School): rectangle
10.36 m wide (u, W->E) x 16.85 m deep (v, S front -> N rear) recovered
from the long edges; south porch notch in polygon matches porch.
Eave 6.4 m (Overture floors). Ridge 9.4 m, bell dormer peak 10.9 m by
photo proportion; manifest total 14.05 m is a floors-based overestimate
and is overridden, flagged. Lightning rod to ~12.3 m.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'ef0ab277-4a07-4ad5-b402-9126313a9121','version':1,
  'outline':[[-106.8990529,46.2698449],[-106.8990071,46.2698358],[-106.8989758,46.2698296],[-106.8989152,46.269976],[-106.8989272,46.2699784],[-106.8989403,46.269981],[-106.8990446,46.2700017],[-106.8991053,46.2698552],[-106.8990859,46.2698514],[-106.8990529,46.2698449]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "04001381", "ef0ab277-4a07-4ad5-b402-9126313a9121"
EAVE, RIDGE = 6.4, 9.4
W, DEP = 10.36, 16.85

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    SW, NW = pts[7], pts[6]
    EV = ((NW[0]-SW[0])/DEP, (NW[1]-SW[1])/DEP)
    EU = (EV[1], -EV[0])                      # east across facade
    def T(u, v): return [SW[0]+u*EU[0]+v*EV[0], SW[1]+u*EU[1]+v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    B.c = tuple(T(W/2, DEP/2))
    faces = {"front": S(0, 0, W, 0), "east": S(W, 0, W, DEP),
             "rear": S(W, DEP, 0, DEP), "west": S(0, DEP, 0, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)            # concrete foundation
        B.strip(seg[0], seg[1], EAVE-0.3, EAVE-0.05, "trim", 0.18)  # boxed cornice
    # --- hipped roof, slight overhang, ridge along v ---
    ov = 0.38
    r0, r1 = T(W/2, 3.4), T(W/2, DEP-3.4)
    c = [T(-ov, -ov), T(W+ov, -ov), T(W+ov, DEP+ov), T(-ov, DEP+ov)]
    B.roof_quad("roof", (c[0], EAVE), (c[1], EAVE), (r0, RIDGE), (r0, RIDGE))
    B.roof_quad("roof", (c[2], EAVE), (c[3], EAVE), (r1, RIDGE), (r1, RIDGE))
    B.roof_quad("roof", (c[1], EAVE), (c[2], EAVE), (r1, RIDGE), (r0, RIDGE))
    B.roof_quad("roof", (c[3], EAVE), (c[0], EAVE), (r0, RIDGE), (r1, RIDGE))
    # brick chimney piercing north slope
    ch = T(W/2+1.6, DEP-4.2); yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [ch[0], 8.9, -ch[1]], [0.66, 1.9, 0.66], yaw=yaw)
    g.box("trim", [ch[0], 9.9, -ch[1]], [0.8, 0.15, 0.8], yaw=yaw)
    # --- front elevation ---
    f = faces["front"]
    for u in (1.85, W-1.85):                                       # ground 2/2 flanking doors
        B.rect(f[0], f[1], u/W, 0.95, 1.55, 3.35, mullions=0)
    B.door(f[0], f[1], 0.5, w=1.9, h0=0.75, h1=3.15, double=True, transom=False)
    for u in (1.85, W-1.85):                                       # upper singles
        B.rect(f[0], f[1], u/W, 0.95, 4.35, 6.0, mullions=0)
    for du in (-0.62, 0.62):                                       # centered smaller pair
        B.rect(f[0], f[1], (W/2+du)/W, 0.82, 4.5, 5.95, mullions=0)
    B.rect(f[0], f[1], 0.5, 2.5, 4.18, 4.5, mat="trim", trim=False, mullions=0)  # placard
    for i in range(6):                                             # placard lettering suggestion
        B.rect(f[0], f[1], (W/2-1.0+i*0.4)/W, 0.22, 4.26, 4.42, mat="accent", trim=False, mullions=0)
    # --- one-story open front porch: pad, 4 squared columns, hipped roof ---
    pu0, pu1, pv = 1.15, W-1.15, -2.15
    pad_c = T(W/2, pv/2)
    g.box("trim", [pad_c[0], 0.32, -pad_c[1]], [pu1-pu0+0.3, 0.64, -pv+0.2], yaw=yaw)
    for i in range(4):
        u = pu0+0.45 + i*(pu1-pu0-0.9)/3
        p = T(u, pv+0.35)
        g.box("trim", [p[0], 1.95, -p[1]], [0.34, 2.65, 0.34], yaw=yaw)   # squared column
        g.box("trim", [p[0], 0.78, -p[1]], [0.46, 0.3, 0.46], yaw=yaw)    # wider base
        g.box("trim", [p[0], 3.32, -p[1]], [0.46, 0.22, 0.46], yaw=yaw)   # capital
    pface = S(pu0, pv, pu1, pv)
    B.strip(pface[0], pface[1], 3.42, 3.68, "trim", 0.14)          # boxed porch cornice
    for seg in (S(pu0, pv, pu0, 0), S(pu1, 0, pu1, pv)):
        B.strip(seg[0], seg[1], 3.42, 3.68, "trim", 0.14)
    papex = T(W/2, pv/2+0.35)
    pc = [T(pu0-0.3, pv-0.3), T(pu1+0.3, pv-0.3), T(pu1+0.3, 0.25), T(pu0-0.3, 0.25)]
    # hipped porch roof with short ridge
    pr0, pr1 = T(W/2-2.2, pv/2), T(W/2+2.2, pv/2)
    B.roof_quad("roof", (pc[0], 3.68), (pc[1], 3.68), (pr1, 4.32), (pr0, 4.32))
    B.roof_quad("roof", (pc[2], 3.68), (pc[3], 3.68), (pr0, 4.32), (pr1, 4.32))
    g.triangle("roof", P(pc[1], 3.68), P(pc[2], 3.68), P(pr1, 4.32))
    g.triangle("roof", P(pc[3], 3.68), P(pc[0], 3.68), P(pr0, 4.32))
    B.steps(pface[0], pface[1], 0.5, w=2.2, top=0.64, n=2)
    # --- gabled bell-tower dormer, protruding beyond facade on brackets ---
    du0, du1 = W/2-1.35, W/2+1.35
    dface = S(du0, -0.32, du1, -0.32)
    B.wall(dface[0], dface[1], 9.55, "wall", 6.15, 0)
    g.triangle("wall", P(T(du0, -0.32), 9.55), P(T(du1, -0.32), 9.55), P(T(W/2, -0.32), 10.9))
    for seg in (S(du0, -0.32, du0, 3.1), S(du1, 3.1, du1, -0.32)):
        B.wall(seg[0], seg[1], 9.55, "wall", 6.15, 0)
        B.rect(seg[0], seg[1], 0.22, 0.62, 7.6, 9.1, mullions=0)   # side 1-light windows
    for sgn, u in ((-1, du0-0.34), (1, du1+0.34)):                 # gable roof + returns
        B.roof_quad("roof", (T(u, -0.62), 9.55), (T(u, 3.4), 9.55),
                    (T(W/2, 3.4), 10.9), (T(W/2, -0.62), 10.9))
        seg = S(u, -0.62, W/2, -0.62)
        B.strip(seg[0], seg[1], 9.28, 9.55, "trim", 0.02)
    B.rect(dface[0], dface[1], 0.5, 0.78, 7.45, 9.15, mullions=0)  # front bell window
    for u in (du0+0.25, du1-0.25):                                # brackets below eave
        for i in range(3):
            seg = S(u, -0.32+i*0.22, u, -0.08+i*0.22)
            B.wall(seg[0], seg[1], 6.2, "trim", 5.55+i*0.22, 0)
    rod = T(W/2, 0.9)
    g.cylinder("accent", [rod[0], 10.85, -rod[1]], 0.035, 1.55, segments=6)  # lightning rod
    # --- side elevations (text fenestration; 2nd-story infill = trim panels) ---
    def side(name, southern_window):
        seg = faces[name]
        # seg runs v 0->DEP for east, DEP->0 for west; t from v
        def tv(v): return v/DEP if name == "east" else (DEP-v)/DEP
        for i, v in enumerate((2.3, 5.1, 7.9, 10.7)):              # southern 2/3 openings
            if i == 0 and not southern_window:
                B.rect(seg[0], seg[1], tv(v), 0.95, 1.55, 3.35, mat="wall", mullions=0)  # infilled
            else:
                B.rect(seg[0], seg[1], tv(v), 0.95, 1.55, 3.35, mullions=0)
            B.rect(seg[0], seg[1], tv(v), 0.95, 4.35, 6.0, mat="wall", mullions=0)       # covered outline
        if name == "west":                                         # pair 1/1 northern third
            for v in (13.9, 15.3):
                B.rect(seg[0], seg[1], tv(v), 0.9, 1.55, 3.35, mullions=0)
                B.rect(seg[0], seg[1], tv(v), 0.9, 4.35, 6.0, mat="wall", mullions=0)
        else:                                                      # east door north end
            B.door(seg[0], seg[1], tv(15.2), w=1.0, h0=0.6, h1=2.9, transom=False)
            B.rect(seg[0], seg[1], tv(13.9), 0.9, 4.35, 6.0, mat="wall", mullions=0)
    side("west", southern_window=False)
    side("east", southern_window=True)
    # --- rear (north): tripled 1/1 west, single east half, infill above ---
    r = faces["rear"]   # u W->0
    for u in (1.7, 3.1, 4.5):
        B.rect(r[0], r[1], (W-u)/W, 0.9, 1.55, 3.35, mullions=0)
        B.rect(r[0], r[1], (W-u)/W, 0.9, 4.35, 6.0, mat="wall", mullions=0)
    B.rect(r[0], r[1], (W-7.6)/W, 0.9, 1.55, 3.35, mullions=0)
    B.rect(r[0], r[1], (W-7.6)/W, 0.9, 4.35, 6.0, mat="wall", mullions=0)
    print(REF, "EU", [round(x, 3) for x in EU], "EV", [round(x, 3) for x in EV])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Howard School", GERS, B,
        [0.96, 0.95, 0.92, 1], [0.34, 0.32, 0.30, 1], [0.28, 0.21, 0.18, 1],
        EAVE, 10.9,
        "Manual bespoke from S7+continuation + Photos pp.1,3,5,7,9 viewed. Two-story "
        "white clapboard, hipped shingle roof boxed cornice, brick chimney north slope, "
        "open front porch 4 squared columns concrete pad/steps, paired doors, placard, "
        "gabled bell-tower dormer on brackets with lightning rod, side/rear fenestration "
        "per text incl. 1986 cedar infill panels. Eave 6.4m Overture floors; ridge 9.4m, "
        "dormer 10.9m by photo (manifest 14.05m overridden, flagged). Well house/outhouses "
        "separate, not modeled. No generator, no photo textures.",
        texture="clapboard")
