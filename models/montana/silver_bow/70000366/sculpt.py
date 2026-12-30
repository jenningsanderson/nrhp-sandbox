#!/usr/bin/env python3
"""MANUAL bespoke: W. A. Clark Mansion (70000366), Butte, 1884-88.
Read nomination S7 + Photos p.1 exterior (caption: view toward northeast;
pp.3+ interiors). Evidence: three-story red brick, white sandstone trim,
Montana brownstone cornice, terra cotta bas-relief panels, slate roof with
iron railing around the top, 1917 rear addition (bedrooms/servants dining),
porphyry retaining walls (site, not modeled), 'modern Elizabethan', 30 rooms.
Photo p.1 (camera SW): chamfered SW corner bay with steep cap + terra cotta
panels between floors, south facade recessed with huge arched 2nd-floor
window + gabled dormer + 1-story columned porch, west facade gabled entrance
porch + arched windows, steep slate hip/gable roof, ornate dormers, tall
chimney. Plain brick building at right of photo is a neighbour, NOT modeled.
Footprint (OSM) irregular 22x32m: main block + north rear addition (1917) +
east bay + SW chamfer - used as-is. Heights by photo proportion (3 tall
stories): eave 11.0m, corner cap/chimney 17.0m; manifest area-default
5.0/8.2m rejected. Plan coords = footprint metres, x east, y north.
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
 {'gersId':'080d6f69-f7cd-4be4-acc1-b941b1ecd581','version':1,
  'outline':[[-112.5401844,46.0146206],[-112.540301,46.0146173],[-112.5402959,46.0145275],[-112.5403649,46.0145255],[-112.5403588,46.0144212],[-112.5404115,46.0143918],[-112.5403407,46.0143307],[-112.5402931,46.0143573],[-112.5402743,46.014341],[-112.5401466,46.0143446],[-112.5401519,46.0144344],[-112.5401258,46.0144351],[-112.5401293,46.0144953],[-112.540177,46.0144939],[-112.5401844,46.0146206]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "70000366", "080d6f69-f7cd-4be4-acc1-b941b1ecd581"
EAVE, TOTAL = 11.0, 17.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # walls on every footprint edge; SW chamfer (edge 5->6) taller corner bay
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        h = 12.3 if i == 5 else EAVE
        B.wall(a, bb, h, "wall", 0, 0)
        B.strip(a, bb, 0, 0.9, "trim", 0.08)            # stone base
        B.strip(a, bb, 3.9, 4.15, "trim", 0.10)         # white stone floor bands
        B.strip(a, bb, 7.6, 7.85, "trim", 0.10)
        if i != 5:
            B.strip(a, bb, 10.35, 10.75, "roof", 0.20)  # brownstone cornice
            B.strip(a, bb, 10.75, EAVE, "trim", 0.12)
    # steep slate roof: frustum over full footprint (hip-like), flat top + railing
    cap = B.mansard_poly(pts, EAVE-0.15, 16.3, 5.6, mat="roof", bell=True)
    for i in range(len(cap)):                            # iron railing (text)
        a, bb = cap[i], cap[(i+1) % len(cap)]
        B.c = (0, 1)
        B.strip(a, bb, 16.75, 16.85, "accent", 0.0)
        L = math.hypot(bb[0]-a[0], bb[1]-a[1]); n = max(1, int(L/0.9))
        for k in range(n+1):
            x = a[0]+(bb[0]-a[0])*k/n; y = a[1]+(bb[1]-a[1])*k/n
            B.column(x, y, 16.3, 16.8, r=0.035, mat="accent", square=True)
    B.c = (sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))
    # SW corner bay pyramidal cap over chamfer quad
    quad = [pts[5], pts[6], [-4.6, -10.6], [-9.6, -5.4]]
    apex = [-7.9, -8.9]
    for i in range(4):
        g.triangle("roof", P(quad[i], 12.3), P(quad[(i+1) % 4], 12.3), P(apex, TOTAL))
    g.sphere("trim", [apex[0], TOTAL-0.18, -apex[1]], 0.22, y_scale=1.2, segments=10, rings=6)
    # tall brick chimney near ridge (photo) + smaller rear stack
    B.chimney(1.5, 2.0, 13.0, TOTAL, w=1.15, mat="wall")
    B.chimney(1.0, 13.5, 12.0, 15.6, w=0.95, mat="wall")
    def dormer(x, y, yaw_deg, w=1.7):
        """Gabled dormer: cheeks box + gable cap + arched window, facing yaw_deg
        (plan direction the window faces, deg from east CCW)."""
        yaw = math.radians(yaw_deg)
        fx, fy = math.cos(yaw), math.sin(yaw)
        cx, cy = x, y
        g.box("wall", [cx, 12.45, -cy], [w, 2.9, 1.9], yaw=math.atan2(-fy, fx) + math.pi/2)
        # gable cap: two slabs meeting at ridge running front-back
        rx, ry = -fy, fx
        for s in (-1, 1):
            e1 = [cx+fx*1.05+rx*s*(w/2+0.18), cy+fy*1.05+ry*s*(w/2+0.18)]
            e2 = [cx-fx*1.05+rx*s*(w/2+0.18), cy-fy*1.05+ry*s*(w/2+0.18)]
            r1 = [cx+fx*1.05, cy+fy*1.05]; r2 = [cx-fx*1.05, cy-fy*1.05]
            g.quad("roof", P(e1, 13.9), P(e2, 13.9), P(r2, 15.0), P(r1, 15.0), u=2, v=1)
        tri = [[cx+fx*1.0-rx*w/2, cy+fy*1.0-ry*w/2], [cx+fx*1.0+rx*w/2, cy+fy*1.0+ry*w/2]]
        g.triangle("wall", P(tri[0], 13.9), P(tri[1], 13.9), P([cx+fx*1.0, cy+fy*1.0], 15.0))
        a = [cx+fx*0.98-rx*w/2, cy+fy*0.98-ry*w/2]; bb = [cx+fx*0.98+rx*w/2, cy+fy*0.98+ry*w/2]
        B.c = (cx-fx*3, cy-fy*3); B.arch(a, bb, 0.5, 0.95, 11.7, 13.75)
        B.c = (0, 1)
    dormer(3.4, -11.85, -90, w=2.1)      # south gabled dormer (photo right)
    dormer(-7.35, -3.0, 180)             # west dormers
    dormer(-7.35, 4.2, 180)
    dormer(7.35, -6.5, 0)                # east dormer
    dormer(1.0, 16.35, 90)               # rear addition north dormer
    # --- fenestration by footprint edge index ---
    def edge(i): return pts[i], pts[(i+1) % len(pts)]
    def win(i, ts, floors=(1, 2, 3), w=1.15, arch_top=False):
        a, bb = edge(i)
        for t in ts:
            if 1 in floors: B.rect(a, bb, t, w, 1.35, 3.55, mullions=1)
            if 2 in floors: B.rect(a, bb, t, w, 5.0, 7.35, mullions=1)
            if 3 in floors:
                if arch_top: B.arch(a, bb, t, w, 8.55, 10.25)
                else: B.rect(a, bb, t, w, 8.55, 10.25, mullions=0)
    # south facade edge 8 (pts8->9): huge arched window + flanking windows
    a, bb = edge(8)
    B.arch(a, bb, 0.52, 2.7, 4.7, 8.6)                       # great arched window
    B.rect(a, bb, 0.52, 2.2, 8.85, 10.3, mat="wall", trim=False, mullions=2)  # terra cotta panel
    win(8, [0.14, 0.88], floors=(1, 2, 3))
    # SW chamfer edge 5: tall narrow windows + terra cotta panels between floors
    a, bb = edge(5)
    for t in (0.34, 0.66):
        B.rect(a, bb, t, 1.05, 1.3, 3.7, mullions=0)
        B.rect(a, bb, t, 1.05, 5.0, 7.5, mullions=0)
        B.arch(a, bb, t, 1.0, 8.6, 11.6)
    for h0, h1 in [(3.95, 4.75), (7.7, 8.45)]:
        B.rect(a, bb, 0.5, 4.6, h0, h1, mat="wall", trim=False, mullions=4)
    # west facade edge 3 (pts3->4): arched windows; entrance porch below centre
    a, bb = edge(3)
    for t in (0.18, 0.82):
        B.arch(a, bb, t, 1.5, 4.9, 7.6); B.rect(a, bb, t, 1.2, 1.35, 3.55, mullions=1)
        B.rect(a, bb, t, 1.05, 8.55, 10.25, mullions=0)
    B.arch(a, bb, 0.5, 1.6, 5.0, 7.7)
    B.door(a, bb, 0.5, w=1.5, h0=0.35, h1=3.3, double=True, transom=True)
    # west return edge 4 (pts4->5) + north-west edge 2, rear addition edges 0,1,13
    win(4, [0.5]); win(2, [0.3, 0.7]); win(0, [0.25, 0.55, 0.85])
    win(1, [0.3, 0.65]); win(13, [0.25, 0.55, 0.85])
    # east bay edges 9,10,11,12 + east wall
    win(9, [0.3, 0.65]); win(11, [0.5]); win(12, [0.5]); win(10, [0.5], floors=(2, 3))
    a, bb = edge(6); win(6, [0.5], floors=(1, 2))            # small south return
    a, bb = edge(7); B.door(a, bb, 0.5, w=1.1, h0=0.3, h1=2.9, transom=False)
    # --- porches (photo): south columned porch + west gabled entrance porch ---
    # south porch in front of edge 8 (y~-13), x -0.5..8.2
    B.box("trim", -0.6, 8.3, -15.35, -12.85, 0, 0.35)        # porch floor
    for x in (-0.2, 2.0, 4.2, 6.4, 8.0):
        B.column(x, -15.05, 0.35, 3.85, r=0.11, mat="trim")
    B.hip(-0.75, 8.45, -15.55, -12.7, 3.85, 5.65, 3.1, mat="roof", over=0.12)
    B.steps(pts[8], pts[9], 0.52, w=2.6, top=0.35, n=2)
    # west porch in front of edge 3 centre (x~-8.25, y -3.4..1.6), gable facing west
    B.box("trim", -10.55, -8.1, -3.6, 1.8, 0, 0.35)
    for y in (-3.3, -0.9, 1.5):
        B.column(-10.3, y, 0.35, 3.8, r=0.11, mat="trim")
    B.gable(-10.7, -7.95, -3.85, 2.05, 3.8, 5.6, axis="x", mat="roof", over=0.12)
    B.steps(pts[3], pts[4], 0.5, w=2.4, top=0.35, n=2)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Clark, W. A., Mansion", GERS, B,
      [0.63, 0.37, 0.30, 1], [0.30, 0.32, 0.37, 1], [0.15, 0.19, 0.24, 1],
      EAVE, TOTAL,
      "Manual bespoke from S7+Photos p.1 exterior viewed (view toward NE). "
      "3-story red brick, white sandstone trim, brownstone cornice, terra cotta "
      "panels, steep slate roof with iron railing, SW corner bay, south+west "
      "columned porches, 1917 rear addition in footprint. Eave 11.0m/total 17.0m "
      "by photo proportion; area-default 5.0/8.2m rejected. Neighbouring plain "
      "brick building in photo not modeled. No generator, no photo textures.",
      texture="brick")
