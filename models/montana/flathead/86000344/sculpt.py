#!/usr/bin/env python3
"""MANUAL bespoke: Gunsight Pass Shelter (86000344), Glacier NP, 1931-32.
Read nomination + Photos pp.1,3 (captions 2,4; photo 2 looking NE).
Evidence: one-story gable-roofed talus-rock cabin, locally quarried undressed
stone randomly coursed with cement chinking/stone spalls, corrugated metal +
boards roof, five log purlins extended beyond the eave, entryway centred in
south wall, small window openings east and west (metal/boards cover wood
frames), low chimney through north gable end, drawing specified 14x16 ft.
Photos: door in SE gable end, long stone side walls, corrugated roof with
big gable overhangs and protruding log purlin ends (3+ visible per end),
small chimney on ridge near NW end, no porch.
FOOTPRINT: Overture/OSM rectangle 5.72(u, NW-SE long axis 128.3deg) x
4.15(v)m vs drawing 16x14ft = 4.88x4.27m. Photo length/width ratio matches
footprint (~1.38) better than drawing (1.14), so footprint kept and the
drawing discrepancy flagged. Entry gable = SE end (south), chimney gable =
NW end (north), windows on NE/SW long sides (east/west).
Heights: manifest area-default eave 3.0/total 5.8 rejected (taller than the
4.15m width; door in photos ~1.9m); eave 2.35, ridge 3.55, chimney 3.85
by photo proportion.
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
 {'gersId':'db2bab72-d4af-4cac-ba74-aca4782c3d2d','version':1,
  'outline':[[-113.7385041,48.6093467],[-113.7385486,48.6093236],[-113.7385004,48.609283],[-113.7384559,48.6093061],[-113.7385041,48.6093467]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000344", "db2bab72-d4af-4cac-ba74-aca4782c3d2d"
TH = math.radians(128.3); EU = (math.cos(TH), math.sin(TH)); EV = (-math.sin(TH), math.cos(TH))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 2.35, 3.55
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(0, 0); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-TH)
    def tube(p1, p2, r, mat, seg=8):
        # cylinder between plan/height points (u,v,h)
        a = [T(p1[0], p1[1])[0], p1[2], -T(p1[0], p1[1])[1]]
        bb = [T(p2[0], p2[1])[0], p2[2], -T(p2[0], p2[1])[1]]
        d = [bb[i]-a[i] for i in range(3)]; L = math.sqrt(sum(x*x for x in d))
        d = [x/L for x in d]
        ref = [0, 1, 0] if abs(d[1]) < 0.9 else [1, 0, 0]
        n1 = [d[1]*ref[2]-d[2]*ref[1], d[2]*ref[0]-d[0]*ref[2], d[0]*ref[1]-d[1]*ref[0]]
        l1 = math.sqrt(sum(x*x for x in n1)); n1 = [x/l1 for x in n1]
        n2 = [d[1]*n1[2]-d[2]*n1[1], d[2]*n1[0]-d[0]*n1[2], d[0]*n1[1]-d[1]*n1[0]]
        ring = []
        for base in (a, bb):
            ring.append([[base[i] + r*(math.cos(2*math.pi*k/seg)*n1[i] +
                                       math.sin(2*math.pi*k/seg)*n2[i]) for i in range(3)]
                         for k in range(seg)])
        for k in range(seg):
            g.quad(mat, ring[0][k], ring[0][(k+1) % seg], ring[1][(k+1) % seg], ring[1][k])
        for base, rr in [(a, ring[0]), (bb, ring[1])]:
            for k in range(seg):
                g.triangle(mat, base, rr[k], rr[(k+1) % seg])
    # stone walls on footprint rectangle; slightly battered base course
    for seg in [S(-2.86, -2.08, 2.86, -2.08), S(2.86, -2.08, 2.86, 2.08),
                S(2.86, 2.08, -2.86, 2.08), S(-2.86, 2.08, -2.86, -2.08)]:
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.42, "wall", 0.13)       # talus base
        B.strip(seg[0], seg[1], 1.12, 1.24, "wall", 0.05)    # coursing ledge
    # gable triangles (stone) at both ends
    for u in (-2.86, 2.86):
        g.triangle("wall", P(T(u, -2.08), EAVE), P(T(u, 2.08), EAVE), P(T(u, 0), RIDGE))
    # corrugated roof planes, big overhangs (photos)
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(-3.45, sgn*2.52), EAVE-0.12), (T(3.45, sgn*2.52), EAVE-0.12),
                    (T(3.45, 0), RIDGE+0.06), (T(-3.45, 0), RIDGE+0.06))
        # corrugation ribs: thin tubes down each slope
        for u in [x*0.62 for x in range(-5, 6)]:
            tube((u, sgn*2.50, EAVE-0.08), (u, sgn*0.06, RIDGE+0.09), 0.022, "accent", seg=5)
    tube((-3.5, 0, RIDGE+0.08), (3.5, 0, RIDGE+0.08), 0.07, "accent")  # ridge log/cap
    # five log purlins extended beyond gable eaves (text + photos)
    for v in (-1.6, -0.8, 0.0, 0.8, 1.6):
        h = RIDGE - (RIDGE-EAVE)*(abs(v)/2.08) - 0.16
        tube((-3.62, v, h), (3.62, v, h), 0.095, "accent")
    # entry centred in SE (south) gable, wood lintel, stone step
    e = S(-2.86, -2.08, -2.86, 2.08)
    B.rect(e[0], e[1], 0.5, 0.95, 0.02, 1.92, mat="accent", trim=False, mullions=0)
    B.rect(e[0], e[1], 0.5, 1.25, 1.92, 2.10, mat="trim", trim=False, mullions=0)
    box_uv("wall", -3.45, -2.86, -0.65, 0.65, 0, 0.18)
    # small boarded window openings on both long sides (east/west)
    for seg, tt in [(S(-2.86, -2.08, 2.86, -2.08), (0.55+2.86)/5.72),
                    (S(2.86, 2.08, -2.86, 2.08), (2.86-0.55)/5.72)]:
        B.rect(seg[0], seg[1], tt, 0.58, 1.22, 1.86, mat="accent", trim=False, mullions=0)
        B.rect(seg[0], seg[1], tt, 0.72, 1.86, 1.98, mat="trim", trim=False, mullions=0)
        B.rect(seg[0], seg[1], tt, 0.10, 1.22, 1.86, mat="trim", trim=False, mullions=0)
    # low stone chimney through NW (north) gable end
    box_uv("wall", 2.18, 2.92, -0.38, 0.38, 2.55, 3.95)
    box_uv("trim", 2.12, 2.98, -0.45, 0.45, 3.95, 4.05)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Gunsight Pass Shelter", GERS, B,
      [0.76, 0.70, 0.60, 1], [0.60, 0.61, 0.60, 1], [0.32, 0.24, 0.17, 1], EAVE, 4.05,
      "Manual bespoke from nomination+Photos pp.1,3 viewed. Undressed talus-stone walls, gable corrugated-metal roof with overhangs and five protruding log purlins, centred SE gable entry, small boarded windows on long sides, low chimney at NW gable. Footprint 5.72x4.15m kept (photo ratio) vs drawing 14x16ft (flagged). Eave 2.35/ridge 3.55/chimney 4.05 by photo proportion (manifest area-default 3.0/5.8 rejected, flagged). No generator, no photo textures.",
      texture="stone")
