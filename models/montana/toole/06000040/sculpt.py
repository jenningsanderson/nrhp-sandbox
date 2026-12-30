#!/usr/bin/env python3
"""MANUAL bespoke: Shelby Town Hall (06000040), 1923, Frank Bossuot.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12: west front,
north, south, east end of south, east, north end of east addition).
Evidence: one-story rectangular stucco-over-wood-frame, concrete foundation,
full daylight basement at north/east (sloping lot), painted white with
Williamsburg blue highlights, raised banding accentuating horizontality,
west facade: full-width concrete stoop (ramp south, steps north), semi-
circular awning reading CHAMBER OF COMMERCE, four decorative pilasters
(corners + either side of centered entry) extending beyond short parapet,
topped with banding/chevrons/rounded caps, dividing facade into 3 bays,
flanking bays centered 1-light fixed windows, parapet sign panel center +
raised rectangular panels flanking. North: 3 main window openings (4-light,
narrow 2-light center, 4-light), raised panel above each, basement door
center + large 2-light sliding windows either side. South: single centered
window, parapet steps down twice east-to-west. East rear addition (2005
expansion of historic entry extension): two-story stucco, basement doors,
very shallow gabled roof. Flat tar roof.
FOOTPRINT: OSM rect 10.3 (west facade) x 13.78m incl. east addition;
main block 11.0m deep + narrower addition, as sculpted.
Heights from daylight-basement grade: entry floor 2.4, parapet 6.9,
pilaster caps 7.7. Overture ML 3.34m rejected - facade-only/too low for
main floor + basement + parapet (flagged). Kiosk in p.1 foreground excluded.
Local: u south->north along west facade, v west->east depth; origin SW corner.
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
 {'gersId':'58c0271b-3772-47ec-b390-1a041a3ebff8','version':2,
  'outline':[[-111.854865,48.504529],[-111.854799,48.504611],[-111.854964,48.504669],[-111.85503,48.504588],[-111.854865,48.504529]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "06000040", "58c0271b-3772-47ec-b390-1a041a3ebff8"
FW, DEPTH, MAIN_V, PARAPET = 10.3, 13.78, 11.0, 6.9

def build():
    pts, b = footprint(GERS)
    sw, nw = pts[3], pts[2]
    eu = [nw[0]-sw[0], nw[1]-sw[1]]; L = math.hypot(*eu); EU = (eu[0]/L, eu[1]/L)
    EV = (EU[1], -EU[0])  # east-ish perpendicular
    def T(u, v): return [sw[0]+u*EU[0]+v*EV[0], sw[1]+u*EU[1]+v*EV[1]]
    B = Builder(pts); B.c = T(FW/2, DEPTH/2); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def face(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    west = face(0, 0, FW, 0); north = face(FW, 0, FW, MAIN_V)
    south = face(0, MAIN_V, 0, 0); east = face(FW, MAIN_V, 0, MAIN_V)
    B.wall(west[0], west[1], PARAPET, "wall")
    B.wall(north[0], north[1], PARAPET, "wall")
    B.wall(east[0], east[1], PARAPET-0.5, "wall")
    # south wall with parapet stepping down toward east (S7/photo p.5)
    for v0, v1, h in [(0, 3.8, PARAPET), (3.8, 7.6, PARAPET-0.35), (7.6, MAIN_V, PARAPET-0.7)]:
        a, bb = face(0, v1, 0, v0); B.wall(a, bb, h, "wall")
    # raised horizontal banding (blue) + basement/main-floor division
    for a, bb in [west, north]:
        B.strip(a, bb, 5.32, 5.52, "accent", 0.07)
        B.strip(a, bb, 2.32, 2.48, "accent", 0.07)
    a, bb = face(0, MAIN_V, 0, 0); B.strip(a, bb, 5.32, 5.52, "accent", 0.07)
    # flat tar roof behind parapet
    g.quad("roof", P(T(0.3, 0.3), 6.55), P(T(FW-0.3, 0.3), 6.55),
           P(T(FW-0.3, MAIN_V-0.3), 6.55), P(T(0.3, MAIN_V-0.3), 6.55), u=4, v=5, normal=[0, 1, 0])
    # --- west facade: pilasters with chevrons + rounded caps
    for u in (0.42, 3.72, 6.58, 9.88):
        box(u, -0.10, 0.68, 0.34, 1.9, 7.28, "wall")
        box(u, -0.12, 0.82, 0.4, 6.95, 7.18, "accent")          # decorative banding
        c = T(u, -0.10); g.sphere("wall", [c[0], 7.42, -c[1]], 0.34, y_scale=0.85, segments=12, rings=8)  # rounded cap
        B.poly(west[0], west[1], u/FW, 0.5, [(-0.5, 6.92), (0.5, 6.92), (0, 6.35)], "accent", 0.30)  # chevron
    # parapet panels: sign panel center, raised panels flanking
    def panel(a, bb, t, w, h0, h1, mat="accent", off=0.08):
        B.poly(a, bb, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], mat, off)
    panel(west[0], west[1], 0.5, 2.6, 5.78, 6.78, "trim", 0.06)
    panel(west[0], west[1], 0.5, 2.38, 5.88, 6.68, "accent", 0.09)
    for u in (2.05, 8.25):
        panel(west[0], west[1], u/FW, 1.9, 6.12, 6.52)
        B.rect(west[0], west[1], u/FW, 1.55, 3.15, 4.72, mullions=0)   # flanking bay windows
    B.door(west[0], west[1], 0.5, w=1.15, h0=2.4, h1=4.62, transom=False)
    # full-width stoop, steps north-center, ramp south (simplified slope slab)
    box(FW/2, -0.62, 8.6, 1.25, 0, 2.4, "trim")  # solid concrete stoop
    B.steps(west[0], west[1], 0.62, w=2.2, top=0.85, n=3)
    # semi-circular awning over stoop (3 angled slabs approximating curve)
    def slab(u0, v0, u1, v1, h):
        g.quad("accent", P(T(u0, v0), h), P(T(u1, v0), h), P(T(u1, v1), h+0.18), P(T(u0, v1), h+0.18), u=3, v=1)
    slab(2.1, -1.45, 8.2, -0.75, 4.82); slab(2.1, -0.75, 8.2, 0.08, 5.0)
    # --- north elevation: 3 window groups, panels, basement door/windows
    for v, w, m in [(2.3, 2.7, 3), (5.5, 1.35, 1), (8.7, 2.7, 3)]:
        B.rect(north[0], north[1], v/MAIN_V, w, 3.45, 5.12, mullions=m)
        panel(north[0], north[1], v/MAIN_V, 1.7, 6.08, 6.48)
    B.door(north[0], north[1], 5.5/MAIN_V, w=1.0, h0=0.12, h1=2.28, transom=False)
    slab_n = face(FW, 4.7, FW, 6.3)
    g.quad("accent", P(T(FW+0.75, 4.7), 2.42), P(T(FW+0.75, 6.3), 2.42),
           P(T(FW-0.05, 6.3), 2.62), P(T(FW-0.05, 4.7), 2.62), u=2, v=1)  # basement door hood
    for v in (2.4, 8.6):
        B.rect(north[0], north[1], v/MAIN_V, 2.3, 0.72, 1.92, mullions=1)
    # corner pilasters north/south ends
    box(FW-0.1, 0.42, 0.34, 0.68, 1.9, 7.28, "wall"); box(0.1, 0.42, 0.34, 0.68, 1.9, 7.28, "wall")
    # --- south elevation: single centered window
    B.rect(south[0], south[1], 0.5, 1.5, 3.45, 5.05, mullions=1)
    B.rect(south[0], south[1], 0.72, 1.3, 0.8, 1.9, mullions=0)
    # --- east addition: narrower, two-story, shallow gable (ridge along v)
    au0, au1 = 2.0, 8.3
    for a, bb in [face(au1, MAIN_V, au1, DEPTH), face(au1, DEPTH, au0, DEPTH), face(au0, DEPTH, au0, MAIN_V)]:
        B.wall(a, bb, 5.95, "wall")
    def rq(a, bb, c, d): g.quad("roof", P(T(*a[:2]), a[2]), P(T(*bb[:2]), bb[2]),
                                 P(T(*c[:2]), c[2]), P(T(*d[:2]), d[2]), u=3, v=2)
    rq((au0-0.25, MAIN_V-0.1, 5.95), (au0-0.25, DEPTH+0.25, 5.95), ((au0+au1)/2, DEPTH+0.25, 6.55), ((au0+au1)/2, MAIN_V-0.1, 6.55))
    rq((au1+0.25, DEPTH+0.25, 5.95), (au1+0.25, MAIN_V-0.1, 5.95), ((au0+au1)/2, MAIN_V-0.1, 6.55), ((au0+au1)/2, DEPTH+0.25, 6.55))
    g.triangle("wall", P(T(au0, DEPTH), 5.95), P(T(au1, DEPTH), 5.95), P(T((au0+au1)/2, DEPTH), 6.55))
    ea = face(au1, DEPTH, au0, DEPTH)
    B.door(ea[0], ea[1], (au1-3.3)/(au1-au0), w=1.0, h0=0.12, h1=2.28, transom=False)
    B.rect(ea[0], ea[1], (au1-6.9)/(au1-au0), 1.3, 3.5, 4.9, mullions=0)
    na = face(au1, MAIN_V, au1, DEPTH)
    B.rect(na[0], na[1], 0.55, 0.85, 3.9, 4.9, mullions=0)   # small north window (p.7)
    sa = face(au0, DEPTH, au0, MAIN_V)
    B.door(sa[0], sa[1], 0.5, w=1.0, h0=0.12, h1=2.28, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Shelby Town Hall", GERS, B,
      [0.92, 0.90, 0.85, 1], [0.35, 0.34, 0.33, 1], [0.25, 0.35, 0.48, 1],
      PARAPET, 7.7,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. White stucco, "
      "Williamsburg-blue banding/panels, 4 pilasters with chevrons and rounded caps "
      "above parapet dividing west facade into 3 bays, sign panel, stoop + awning, "
      "north 4/2/4-light windows over daylight basement, south single window with "
      "stepped parapet, narrower east addition with shallow gable. Parapet 6.9/caps "
      "7.7 from basement grade; Overture ML 3.34 rejected (flagged). No generator, "
      "no photo textures.", texture="stucco")
