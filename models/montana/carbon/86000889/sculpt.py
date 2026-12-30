#!/usr/bin/env python3
"""MANUAL bespoke: House on Railroad Avenue / Collins Brick Residence
(86000889), Joliet, 1908, Tom Collins. Read nomination text + Photos p.1
(looking north, caption p.2).
Evidence: 1.5-story square common-bond brick English pattern-book cottage,
26x28 ft, 13-ft walls; steep pyramidal hipped roof, green wood shingles,
crown/bed molding at enclosed eaves; hipped dormer centered over facade
with paired 1/1 double-hung; steep gable portico on sweeping solid braces
sitting on a brick wall, centered 12-light door flanked by large cottage
window + 12-light fixed window; darker brick header row + corner accents
on facade and west wall; brick chimney centered on exterior west wall,
braced with iron rods, flanked by 1/1 and a row of three 6/6; east wall
12-light door + 1/1; intersecting gable to rear (north) with small shed-
roof wood-frame side entry on its east wall; flat window lintels; cobble
retaining wall / rise setting (site, not modeled).
Local frame from Overture footprint: u along SE facade (pts[2]->pts[3],
9.46 m), v inward NNW (14.0 m total incl. rear gable wing). Main block
9.46 x 8.6 m (text 26x28 ft = 7.9x8.5 m; footprint width kept, flagged),
rear wing narrower. Eave 4.0 m = 13-ft walls in text (overrides ML
4.83 m); pyramid apex 8.3 m (Overture total 8.5 m kept approx).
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
 {'gersId':'b6ee1793-2adf-4065-a6eb-3ef9f24d8826','version':2,
  'outline':[[-108.970677,45.486134],[-108.970788,45.486099],[-108.970714,45.485984],[-108.970603,45.486018],[-108.970677,45.486134]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86000889", "b6ee1793-2adf-4065-a6eb-3ef9f24d8826"
EAVE, APEX = 4.0, 8.3

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    C, D, Bp = pts[2], pts[3], pts[1]
    W = math.hypot(D[0]-C[0], D[1]-C[1]); DEP = math.hypot(Bp[0]-C[0], Bp[1]-C[1])
    EU = ((D[0]-C[0])/W, (D[1]-C[1])/W); EV = ((Bp[0]-C[0])/DEP, (Bp[1]-C[1])/DEP)
    def T(u, v): return [C[0]+u*EU[0]+v*EV[0], C[1]+u*EU[1]+v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    B.c = tuple(T(W/2, 4.3))
    MD = 8.6                      # main block depth
    # --- main block walls ---
    faces = {"front": S(0, 0, W, 0), "west": S(0, MD, 0, 0),
             "east": S(W, 0, W, MD), "rear": S(W, MD, 0, MD)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.45, "accent", 0.05)       # darker brick base
        B.strip(seg[0], seg[1], EAVE-0.32, EAVE-0.08, "trim", 0.14)  # crown/bed molding, enclosed eave
    # darker brick header row + corner accents, facade + west (text)
    for name in ("front", "west"):
        seg = faces[name]
        B.strip(seg[0], seg[1], 3.05, 3.28, "accent", 0.06)
    for u in (0.25, W-0.25):
        B.rect(faces["front"][0], faces["front"][1], u/W, 0.5, 0.45, EAVE-0.32,
               mat="accent", trim=False, mullions=0)
    # --- steep pyramidal hipped roof (green shingles), slight overhang ---
    ov = 0.28; apex = T(W/2, MD/2)
    corners = [T(-ov, -ov), T(W+ov, -ov), T(W+ov, MD+ov), T(-ov, MD+ov)]
    for i in range(4):
        g.triangle("roof", P(corners[i], EAVE), P(corners[(i+1) % 4], EAVE), P(apex, APEX))
    # --- hipped dormer centered over facade, paired 1/1 ---
    du0, du1 = W/2-1.3, W/2+1.3
    dface = S(du0, 0.55, du1, 0.55)
    B.wall(dface[0], dface[1], 6.5, "wall", 4.35, 0)
    for seg in (S(du0, 0.55, du0, 2.6), S(du1, 2.6, du1, 0.55)):
        B.wall(seg[0], seg[1], 6.5, "roof", 4.3, 0)
    for t in (0.28, 0.72):
        B.rect(dface[0], dface[1], t, 0.78, 4.95, 6.35, mullions=0)
    dapex = T(W/2, 1.9)
    dc = [T(du0-0.22, 0.33), T(du1+0.22, 0.33), T(du1+0.22, 2.8), T(du0-0.22, 2.8)]
    for i in range(4):
        g.triangle("roof", P(dc[i], 6.5), P(dc[(i+1) % 4], 6.5), P(dapex, 7.45))
    # --- facade: centered 12-light door, cottage window, 12-light fixed ---
    f = faces["front"]
    B.door(f[0], f[1], 0.5, w=1.05, h0=0.35, h1=2.55, transom=False)
    for i in range(3):  # door lights suggestion
        B.rect(f[0], f[1], 0.5, 0.8, 1.55+i*0.32, 1.8+i*0.32, mat="trim", trim=False, mullions=2)
    B.rect(f[0], f[1], 0.22, 1.55, 0.95, 2.75, mullions=1)     # large cottage window
    B.rect(f[0], f[1], 0.78, 1.05, 1.05, 2.65, mullions=2)     # 12-light fixed
    B.steps(f[0], f[1], 0.5, w=1.7, top=0.35, n=2)
    # steep gable portico on sweeping solid braces, sitting on brick walls
    pu0, pu1, pv = W/2-1.25, W/2+1.25, -1.35
    for u in (pu0, pu1):  # low brick side walls the braces sit on
        seg = S(u, pv, u, 0)
        B.wall(seg[0], seg[1], 1.05, "wall", 0, 0)
        seg2 = S(u, pv, u, 0)
        B.strip(seg2[0], seg2[1], 1.05, 1.16, "trim", 0.05)
    # sweeping braces: stepped diagonal panels from brick wall to portico eave
    for u in (pu0+0.08, pu1-0.08):  # solid sweeping brace panels
        curve = [(pv + 1.35*(i/6)**1.6, 1.16 + 2.0*(i/6)) for i in range(7)]
        poly = [(pv, 1.16)] + curve + [(0.05, 3.2), (0.05, 1.16)]
        for i in range(1, len(poly)-1):
            g.triangle("trim", P(T(u, poly[0][0]), poly[0][1]),
                       P(T(u, poly[i][0]), poly[i][1]), P(T(u, poly[i+1][0]), poly[i+1][1]))
    # portico gable roof, ridge along v, steep; open gable front with arch trim
    pridge_f, pridge_b = T(W/2, pv-0.15), T(W/2, 0.25)
    for sgn in (-1, 1):
        eave_f = T(W/2+sgn*1.45, pv-0.15); eave_b = T(W/2+sgn*1.45, 0.25)
        B.roof_quad("roof", (eave_f, 3.2), (eave_b, 3.2), (pridge_b, 4.75), (pridge_f, 4.75))
    g.triangle("wall", P(T(pu0-0.2, pv), 3.2), P(T(pu1+0.2, pv), 3.2), P(T(W/2, pv), 4.75))
    # --- west wall: exterior chimney centered, 1/1 + row of three 6/6 ---
    wseg = faces["west"]  # from rear (v=MD) to front (v=0); t measured from rear
    def tw(v): return (MD-v)/MD
    B.rect(wseg[0], wseg[1], tw(1.7), 0.95, 1.0, 2.7, mullions=0)          # 1/1 front side
    for dv in (-1.05, 0, 1.05):                                            # row of 3 6/6 rear side
        B.rect(wseg[0], wseg[1], tw(6.6+dv), 0.8, 1.15, 2.55, mullions=1)
    ch = T(-0.42, MD/2); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [ch[0], 3.1, -ch[1]], [0.72, 6.2, 0.98], yaw=yaw)        # exterior stack
    g.box("trim", [ch[0], 6.28, -ch[1]], [1.0, 0.16, 1.3], yaw=yaw)
    for dv in (-0.45, 0.45):                                               # iron tie rods
        p0, p1 = T(-0.85, MD/2+dv), T(0.1, MD/2+dv*2.2)
        g.box("accent", [(p0[0]+p1[0])/2, 4.6, -(p0[1]+p1[1])/2], [1.15, 0.05, 0.05],
              yaw=math.atan2(-(p1[1]-p0[1]), p1[0]-p0[0]))
    # --- east wall: 12-light door + 1/1 ---
    eseg = faces["east"]  # v 0->MD
    B.door(eseg[0], eseg[1], 2.2/MD, w=1.0, h0=0.3, h1=2.5, transom=False)
    B.rect(eseg[0], eseg[1], 5.6/MD, 0.95, 1.0, 2.7, mullions=0)
    B.steps(eseg[0], eseg[1], 2.2/MD, w=1.4, top=0.3, n=2)
    # --- rear intersecting gable wing ---
    wu0, wu1 = W/2-2.3, W/2+2.3; wv1 = DEP-0.2
    wing = {"west": S(wu0, wv1, wu0, MD-0.5), "east": S(wu1, MD-0.5, wu1, wv1),
            "rear": S(wu1, wv1, wu0, wv1)}
    for seg in wing.values():
        B.wall(seg[0], seg[1], 3.3, "wall")
        B.strip(seg[0], seg[1], 0, 0.45, "accent", 0.05)
    # gable roof ridge along v
    for sgn, u in ((-1, wu0-0.25), (1, wu1+0.25)):
        B.roof_quad("roof", (T(u, MD-0.6), 3.3), (T(u, wv1+0.25), 3.3),
                    (T(W/2, wv1+0.25), 5.45), (T(W/2, MD-0.6), 5.45))
    g.triangle("wall", P(T(wu0, wv1), 3.3), P(T(wu1, wv1), 3.3), P(T(W/2, wv1), 5.45))
    B.rect(wing["rear"][0], wing["rear"][1], 0.5, 0.9, 1.1, 2.6, mullions=0)
    B.rect(wing["west"][0], wing["west"][1], 0.45, 0.9, 1.1, 2.6, mullions=0)
    # shed-roof wood-frame side entry on east wall of rear gable
    su, sv0, sv1 = wu1+1.15, MD+1.2, MD+3.4
    for seg in (S(su, sv0, su, sv1), S(wu1, sv0, su, sv0), S(su, sv1, wu1, sv1)):
        B.wall(seg[0], seg[1], 2.55, "trim")
    B.roof_quad("roof", (T(su+0.18, sv0-0.15), 2.55), (T(su+0.18, sv1+0.15), 2.55),
                (T(wu1-0.1, sv1+0.15), 3.15), (T(wu1-0.1, sv0-0.15), 3.15))
    es = S(su, sv0, su, sv1)
    B.door(es[0], es[1], 0.5, w=0.95, h0=0.25, h1=2.35, transom=False)
    print(REF, "W", round(W, 2), "DEP", round(DEP, 2))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "House on Railroad Avenue", GERS, B,
        [0.62, 0.40, 0.30, 1], [0.34, 0.46, 0.36, 1], [0.30, 0.16, 0.12, 1],
        EAVE, APEX,
        "Manual bespoke from nomination text + Photos p.1 viewed (looking north). "
        "Common-bond brick 1.5-story cottage, steep green-shingle pyramidal hip, "
        "hipped dormer paired 1/1, steep gable portico on sweeping braces over low "
        "brick walls, exterior west chimney with tie rods, rear intersecting gable "
        "with shed side entry. Eave 4.0m from text 13-ft walls (ML 4.83m overridden); "
        "apex 8.3m. Footprint 9.46x14.0m kept; text plan 26x28ft narrower than "
        "footprint width (flagged). No generator, no photo textures.",
        texture="brick")
