#!/usr/bin/env python3
"""MANUAL bespoke: Russell School (94000910), Kalispell, 1939 PWA, Fred Brinkman.
Read nomination text S7/S8 + Photos PDF pp.1,3,5,7,9,11,13,15,17 (captions
even pp.; p.1 aspect SE, p.11/13 entrance aspect SW, Dec 1992).
Evidence: one-story tan/cream brick, Moderne, plain cream brick relieved by
horizontal lines, black vitrified brick base, light-blue window trim/coping,
massive clean-cut entrance with chromium grill-work transoms + electroliers,
globe plaque over triple doors (p.13), large grouped classroom windows,
continuous glazed band on 1955 east addition (p.3), taller blank gymnasium
block NE (pp.1,3), 1950 NW/NE corner rooms, flat built-up roof, chimney at
rear (p.15). Separate small classroom building north (p.17) is NOT in the
Overture polygon and is not modeled (flagged).
Footprint: Overture polygon is the whole connected complex (87x74m bbox,
original + 1950/1955 additions + gym) - used as-is, walls on every edge.
Principal facade = south boundary (SW wing edge 4->5 + long south edge
6->7): entrance pavilion at west end of edge 6->7 projecting south toward
W. Nevada St., justified by pp.1/11/13 (entrance west of glazed east wing,
same south plane, SW/SE aspects) - render1/2 placed it on courtyard edge
12->13 where the SW wing hid it, corrected in iteration 3. Glazed band of
p.3 occupies eastern part of edge 6->7.
Heights: parapet 4.7m, entrance 6.0m, gym 7.6m by photo proportion;
Overture ML 5.31m is a complex-wide average, retained only as cross-check.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'fc2a3d65-d2fc-4f2c-8065-32fe6e1c3828','version':2,
  'outline':[[-114.3208988,48.2057259],[-114.3209966,48.205709],[-114.3209423,48.2055625],[-114.3209209,48.2055651],[-114.3208962,48.2054928],[-114.3206571,48.2055341],[-114.3206713,48.2055704],[-114.3198707,48.2057039],[-114.3200414,48.2061623],[-114.3205507,48.2060826],[-114.3204488,48.2058279],[-114.3202865,48.2058556],[-114.320272,48.2058135],[-114.3207699,48.2057271],[-114.3207795,48.2057518],[-114.3206282,48.2058416],[-114.3206781,48.2059846],[-114.3208893,48.2060245],[-114.321044,48.205927],[-114.3209924,48.2057895],[-114.3209176,48.205774],[-114.3208988,48.2057259]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
REF, GERS = "94000910", "fc2a3d65-d2fc-4f2c-8065-32fe6e1c3828"
PARAPET, ENTRANCE_H, GYM_H = 4.7, 6.0, 7.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    n = len(pts)
    # --- main complex walls on footprint, black base, horizontal Moderne lines
    for i in range(n):
        a, bb = pts[i], pts[(i + 1) % n]
        if math.hypot(bb[0]-a[0], bb[1]-a[1]) < 0.8: continue
        B.wall(a, bb, PARAPET, "wall", 0, 0)
        B.strip(a, bb, 0, 0.55, "accent", 0.05)          # black vitrified base
        B.strip(a, bb, 1.05, 1.18, "accent", 0.06)       # horizontal lines
        B.strip(a, bb, 3.95, 4.10, "accent", 0.06)
        B.strip(a, bb, PARAPET-0.22, PARAPET, "trim", 0.10)  # light coping
    # flat built-up roof slab (ear-clipped footprint)
    for i, j, k in bm.ear_clip([list(p) for p in pts]):
        g.triangle("roof", P(pts[i], PARAPET-0.12), P(pts[j], PARAPET-0.12),
                   P(pts[k], PARAPET-0.12), normal=[0, 1, 0])
    # --- gymnasium: taller blank block, NE portion (split east block by a
    # line from mid(9,10) to mid(8,7)); walls raised, own flat roof
    def mid(p, q): return [(p[0]+q[0])/2, (p[1]+q[1])/2]
    gym = [pts[9], pts[8], mid(pts[8], pts[7]), mid(pts[9], pts[10])]
    # inset gym slightly so its walls read inside the parapet line
    cx = sum(p[0] for p in gym)/4; cy = sum(p[1] for p in gym)/4
    gym = [[p[0]+(cx-p[0])*0.012, p[1]+(cy-p[1])*0.012] for p in gym]
    for i in range(4):
        a, bb = gym[i], gym[(i+1) % 4]
        B.wall(a, bb, GYM_H, "wall", PARAPET-0.3, 0.02)
        B.strip(a, bb, GYM_H-0.25, GYM_H, "trim", 0.12)
        B.strip(a, bb, 5.6, 5.75, "accent", 0.08)
    for i, j, k in bm.ear_clip([list(p) for p in gym]):
        g.triangle("roof", P(gym[i], GYM_H-0.1), P(gym[j], GYM_H-0.1),
                   P(gym[k], GYM_H-0.1), normal=[0, 1, 0])
    # small square gym windows high on east wall (p.3)
    B.rect(gym[1], gym[2], 0.35, 1.0, 5.9, 6.9, mullions=0)
    B.rect(gym[1], gym[2], 0.62, 1.0, 5.9, 6.9, mullions=0)
    # --- entrance pavilion projecting south from edge 12->13, near its west
    # third (west of glazed east wing, pp.1/11); stepped Moderne parapet
    a, bb = pts[6], pts[7]
    d = [bb[0]-a[0], bb[1]-a[1]]; L = math.hypot(*d); u = [d[0]/L, d[1]/L]
    out = [u[1], -u[0]]  # southward for this edge direction
    if out[1] > 0: out = [-out[0], -out[1]]
    cen = [a[0]+d[0]*0.10, a[1]+d[1]*0.10]
    def T(s, o): return [cen[0]+u[0]*s+out[0]*o, cen[1]+u[1]*s+out[1]*o]
    pav = [T(-4.9, 0), T(4.9, 0), T(4.9, 3.4), T(-4.9, 3.4)]
    # pavilion front/sides (front = pav[3]->pav[2] facing south)
    for s0, s1 in [(pav[2], pav[3]), (pav[3], pav[0]), (pav[1], pav[2])]:
        B.wall(s0, s1, ENTRANCE_H, "wall", 0, 0)
        B.strip(s0, s1, 0, 0.55, "accent", 0.05)
    for i, j, k in bm.ear_clip([list(p) for p in pav]):
        g.triangle("roof", P(pav[i], ENTRANCE_H-0.1), P(pav[j], ENTRANCE_H-0.1),
                   P(pav[k], ENTRANCE_H-0.1), normal=[0, 1, 0])
    front = (pav[3], pav[2])
    # stepped parapet cheeks + central raised panel, globe plaque, canopy
    for t, w, h in [(0.08, 1.1, 6.45), (0.92, 1.1, 6.45), (0.5, 3.4, 6.3)]:
        B.rect(front[0], front[1], t, w, ENTRANCE_H-0.05, h, mat="wall", trim=False, mullions=0)
    B.disc(front[0], front[1], 0.5, 0.85, 5.15, mat="trim", ring=True)
    B.strip(front[0], front[1], 3.95, 4.25, "trim", 0.42)   # entrance canopy slab band
    # triple doors with ornamental grill transoms (p.13)
    for t in (0.36, 0.5, 0.64):
        B.door(front[0], front[1], t, w=1.05, h0=0.35, h1=2.9, transom=False)
        B.rect(front[0], front[1], t, 1.05, 3.0, 3.85, mat="accent", mullions=2)
    B.steps(front[0], front[1], 0.5, w=4.6, top=0.35, n=3)
    # electroliers: globe lamps on pedestals flanking doors (p.13)
    for s in (-3.4, 3.4):
        p = T(s, 3.9); B.column(p[0], p[1], 0, 3.1, r=0.09, mat="accent")
        B.box("trim", p[0]-0.22, p[0]+0.22, p[1]-0.22, p[1]+0.22, 3.1, 3.55)
    # --- fenestration
    def grouped(edge, ts, w=3.4, h0=1.5, h1=3.8):
        for t in ts: B.rect(edge[0], edge[1], t, w, h0, h1, mullions=3)
    # principal south facade east of pavilion, then courtyard facade windows
    grouped((pts[6], pts[7]), [0.23, 0.31], w=3.6, h0=1.35, h1=3.95)
    grouped((pts[12], pts[13]), [0.15, 0.4, 0.65, 0.88], w=3.4, h0=1.4, h1=3.85)
    # 1955 east addition: continuous glazed band (p.3)
    e = (pts[6], pts[7])
    # continuous glazing backing over eastern bays only (segment of edge)
    seg_a = [e[0][0]+(e[1][0]-e[0][0])*0.40, e[0][1]+(e[1][1]-e[0][1])*0.40]
    B.strip(seg_a, e[1], 1.3, 4.0, "accent", 0.045)
    for i in range(6):
        B.rect(e[0], e[1], 0.45+i*0.095, 5.2, 1.35, 3.95, mullions=4)
    # west/southwest classroom wings (pp.5,7,9): grouped windows, side doors
    grouped((pts[0], pts[1]), [0.5], w=3.0)
    grouped((pts[1], pts[2]), [0.3, 0.65], w=3.2)
    grouped((pts[4], pts[5]), [0.35, 0.7], w=3.2)
    grouped((pts[18], pts[19]), [0.35, 0.7], w=3.0)
    grouped((pts[17], pts[18]), [0.5], w=3.0)
    grouped((pts[15], pts[16]), [0.5], w=3.0)
    B.door(pts[19], pts[20], 0.5, w=1.4, h0=0.2, h1=2.7, double=True, transom=False)
    B.steps(pts[19], pts[20], 0.5, w=2.2, top=0.2, n=2)
    # north/rear elevations (p.15): regular classroom windows + doors
    grouped((pts[16], pts[17]), [0.3, 0.65], w=3.2)
    grouped((pts[9], pts[10]), [0.25, 0.55, 0.85], w=3.0)
    grouped((pts[7], pts[8]), [0.2, 0.45], w=2.6, h0=1.6, h1=3.6)
    B.door(pts[14], pts[15], 0.5, w=1.3, h0=0.2, h1=2.7, double=True, transom=False)
    # rear chimney (p.15) + small roof vents
    B.chimney(-18, 8, PARAPET-0.2, 7.0, w=1.1)
    B.box("trim", 18, 20.5, 2, 4.5, PARAPET-0.1, PARAPET+0.7)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Russell School", GERS, B,
        [0.82, 0.74, 0.60, 1], [0.38, 0.36, 0.34, 1], [0.13, 0.16, 0.20, 1],
        PARAPET, GYM_H,
        "Manual bespoke from nomination text + Photos pp.1,3,5,7,9,11,13,15,17 viewed. "
        "One-story cream/tan brick Moderne complex on Overture footprint (original+1950/1955 "
        "additions+gym), black vitrified base, horizontal lines, projecting entrance pavilion "
        "with triple doors/grill transoms/globe plaque on south facade, glazed east-addition band, "
        "taller gym block 7.6m, parapet 4.7m (Overture ML 5.31m complex average cross-check). "
        "Separate north classroom bldg (photo p.17) not in footprint, not modeled. No generator, no photo textures.",
        texture="brick")
