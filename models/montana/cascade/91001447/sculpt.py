#!/usr/bin/env python3
"""MANUAL bespoke model: Ursuline Academy (91001447), 2300 Central Ave, Great Falls.
Read Section 7 (pp.1-6 continuation) from .cache-nrhp-text/91001447.txt and
viewed Photos PDF all 20 pp. (p.1 gym south, p.3 south end center wing, p.5 west,
p.7 academy+gym south, p.9 north at NE corner, p.11 architect perspective north,
p.13 east, p.15 main north entrance, p.17 gym west entry, p.19 west at NW).
Cache-first, no NPS fetch.
Evidence: 176x130 ft cruciform center mass head north to Central Ave, full-length
west student dormitory wing, shorter east Sisters wing, recessed stair halls,
courtyards; 4-story dark red/purple brick, 3.5 stories above grade, square
6-story tower over main entrance (+2 stories), flat roofs, crenellated parapets
terra-cotta copings, light-brick quoins/belt courses/window surrounds, north
7-element composition (dorm end / stair / transept / tower / transept / stair /
dorm end) with phalanxes of five 1-over-1 windows, stair 3 narrow at half
levels, Tudor-arch main entrance, tower 5-window bay + 5 studio windows, Latin
cross, corner pinnacles with pyramidal terra-cotta roofs, chapel 3 monumental
stained-glass Tudor windows each side of south center wing, bottom courtyard
balcony row at student wing, small south additions/garage.
Footprint (56.7x43.7 m) matches academy plan; detached gymnasium SW of academy
is a separate contributing building NOT in this footprint, not modeled here.
Heights: main parapet 11.3 m Overture; tower 17.4 m by +2 stories/photo ratio
(labeled inference). No photo textures.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'ac6c592a-90ee-4899-a635-c32832852df5','version':2,
  'outline':[[-111.2673633,47.5047598],[-111.2673684,47.5044069],[-111.2671508,47.5044051],[-111.2671486,47.5045645],[-111.2670895,47.504564],[-111.2670923,47.5044016],[-111.2670372,47.5044009],[-111.2670368,47.5043859],[-111.2668783,47.5043847],[-111.2668761,47.5045431],[-111.2669292,47.5045428],[-111.2669292,47.5045749],[-111.2667777,47.5045733],[-111.2667782,47.5045573],[-111.2666178,47.5045561],[-111.2666146,47.5047787],[-111.266796,47.5047799],[-111.266797,47.5047478],[-111.2672131,47.5047501],[-111.2672128,47.5047582],[-111.2673633,47.5047598]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "91001447", "ac6c592a-90ee-4899-a635-c32832852df5"
MAIN_H, TOWER_H = 11.3, 17.4
# zones from footprint: west dorm / center-north / center-south chapel / east dorm
ZONES = [(-25.7, -9.3, -21.8, 17.4), (-9.3, 18.7, -3.2, 16.4),
         (-4.9, 11.3, -24.0, -3.2), (18.7, 31.0, -5.1, 19.6)]
ROWS = [(0.75, 1.95), (2.85, 5.05), (6.05, 7.95), (8.65, 10.45)]

class B(Builder):
    def face(self, a, b, ref, h=MAIN_H, mat="wall"):
        self.wall(a, b, h, mat, 0.0, 0.0, ref)
        # belt courses of light brick + architrave below parapet
        for h0, h1, off in [(2.35, 2.62, 0.09), (5.55, 5.82, 0.09), (10.62, 10.95, 0.14)]:
            self.strip(a, b, h0, h1, "trim", off, ref)
    def merlons(self, a, b, ref, h=MAIN_H, spacing=1.7):
        n, L = self.outward(a, b, ref)
        count = max(2, int(L / spacing))
        yaw = math.atan2(-(b[1]-a[1])/L, (b[0]-a[0])/L)
        for i in range(count):
            t = (i + 0.5) / count
            cx = a[0] + (b[0]-a[0])*t + n[0]*0.05
            cy = a[1] + (b[1]-a[1])*t + n[1]*0.05
            self.g.box("trim", [cx, h+0.22, -cy], [0.85, 0.44, 0.28], yaw=yaw)
    def win_row(self, a, b, ref, centers_t, w=0.78):
        for t in centers_t:
            for j, (h0, h1) in enumerate(ROWS):
                ww = w if j else w*0.9
                self.window(a, b, t, ww, h0, h1, mullions=0, transom=(j > 0), ref=ref)
    def side_windows(self, a, b, ref, spacing=3.1, skip=()):
        n, L = self.outward(a, b, ref)
        count = max(1, int(L / spacing))
        ts = [(i+0.5)/count for i in range(count) if all(abs((i+0.5)/count-s) > 0.09 for s in skip)]
        self.win_row(a, b, ref, ts)

def build():
    pts, _ = footprint(GERS)
    b = B(pts)
    # --- massing walls by zone (overlaps are interior, hidden) ---
    for (x0, x1, y0, y1) in ZONES:
        ref = ((x0+x1)/2, (y0+y1)/2)
        b.face((x0, y1), (x1, y1), ref)          # north
        b.face((x1, y1), (x1, y0), ref)          # east
        b.face((x1, y0), (x0, y0), ref)          # south
        b.face((x0, y0), (x0, y1), ref)          # west
        # light-brick corner quoins (pilaster strips)
        for cx, cy in [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]:
            b.box_at((cx, cy), [0.55, MAIN_H, 0.55], MAIN_H/2, "trim")
    for (x0, x1, y0, y1) in ZONES:  # zoned flat roofs (concave slab ear-clip occluded facade)
        b.box_at(((x0+x1)/2, (y0+y1)/2), [x1-x0-0.6, 0.16, y1-y0-0.6], MAIN_H-0.5, "roof")
    # parapet wall several feet above architrave, concealing flat roof (S7 p.2)
    for (x0, x1, y0, y1) in ZONES:
        ref = ((x0+x1)/2, (y0+y1)/2)
        for a, bb in [((x0,y1),(x1,y1)),((x1,y1),(x1,y0)),((x1,y0),(x0,y0)),((x0,y0),(x0,y1))]:
            b.strip(a, bb, MAIN_H-0.35, MAIN_H+0.55, "wall", 0.02, ref)
            b.strip(a, bb, MAIN_H+0.42, MAIN_H+0.58, "trim", 0.1, ref)
    # crenellated parapets on outer north/east/west/south edges
    b.merlons((-25.7, 17.4), (-9.3, 17.4), (-17, 0), h=MAIN_H+0.55)
    b.merlons((-9.3, 16.4), (18.7, 16.4), (4, 0), h=MAIN_H+0.55)
    b.merlons((18.7, 19.6), (31.0, 19.6), (25, 0), h=MAIN_H+0.55)
    b.merlons((31.0, 19.6), (31.0, -5.1), (20, 7), h=MAIN_H+0.55)
    b.merlons((-25.7, -21.8), (-25.7, 17.4), (-17, 0), h=MAIN_H+0.55)
    b.merlons((-4.9, -24.0), (11.3, -24.0), (3, -10), h=MAIN_H+0.55)

    # --- north facade: 7 elements, phalanxes of five (text S7 p.1) ---
    # dormitory ends (full height, forward) + transepts: five windows each
    north_groups = [((-25.7, 17.4), (-13.4, 17.4), (-19, 0)),
                    ((-9.4, 16.4), (-1.4, 16.4), (-5, 0)),
                    ((7.0, 16.4), (15.0, 16.4), (11, 0)),
                    ((18.7, 19.6), (31.0, 19.6), (25, 0))]
    for a, bb, ref in north_groups:
        b.win_row(a, bb, ref, [0.14, 0.32, 0.5, 0.68, 0.86])
    # stair halls: 3 narrow windows at half-story landing heights + vestibule
    for cx in (-11.4, 17.0):
        a, bb = (cx-2.0, 16.4), (cx+2.0, 16.4)
        for t in (0.28, 0.5, 0.72):
            b.window(a, bb, t, 0.55, 3.6, 5.2, ref=(cx, 0))
            b.window(a, bb, t, 0.55, 6.7, 8.3, ref=(cx, 0))
        # vestibule house projection, secondary double door, cross emblem
        b.box_at((cx, 16.9), [3.4, 4.1, 1.1], 2.05, "wall")
        b.box_at((cx, 16.9), [3.7, 0.35, 1.35], 4.25, "trim")
        b.door((cx-1.7, 17.45), (cx+1.7, 17.45), 0.5, w=1.6, h0=0.7, h1=3.1,
               ref=(cx, 0), transom_h=0.55)
        b.steps((cx-1.7, 17.45), (cx+1.7, 17.45), 0.5, w=2.2, top=0.7, nsteps=3, ref=(cx, 0))
        b.rect((cx-1.7, 17.45), (cx+1.7, 17.45), 0.5, 0.16, 3.55, 4.05, "trim", 0.09, (cx, 0))
        b.rect((cx-1.7, 17.45), (cx+1.7, 17.45), 0.5, 0.5, 3.78, 3.9, "trim", 0.09, (cx, 0))

    # --- six-story tower over main entrance, centered x=2.8 ---
    tx0, tx1, ty0, ty1 = -1.4, 7.0, 10.2, 17.9
    tc = ((tx0+tx1)/2, (ty0+ty1)/2)
    b.box_at(tc, [tx1-tx0, TOWER_H, ty1-ty0], TOWER_H/2, "wall")
    for cx, cy in [(tx0, ty1), (tx1, ty1), (tx1, ty0), (tx0, ty0)]:
        b.box_at((cx, cy), [0.85, TOWER_H, 0.85], TOWER_H/2, "trim")  # quoined pilasters
    tn = ((tx0, ty1), (tx1, ty1)); te = ((tx1, ty1), (tx1, ty0)); tw = ((tx0, ty0), (tx0, ty1))
    for a, bb in (tn, te, tw):
        b.strip(a, bb, 10.62, 10.95, "trim", 0.16, tc)
        b.strip(a, bb, 15.95, 16.3, "trim", 0.18, tc)   # tower architrave
        b.merlons(a, bb, tc, h=TOWER_H-0.45, spacing=1.55)
    b.box_at(tc, [tx1-tx0-0.5, 0.18, ty1-ty0-0.5], TOWER_H-0.35, "roof")
    # corner pinnacles with pyramidal terra-cotta roofs + finials
    for cx, cy in [(tx0+0.3, ty1-0.3), (tx1-0.3, ty1-0.3), (tx1-0.3, ty0+0.3), (tx0+0.3, ty0+0.3)]:
        b.box_at((cx, cy), [1.05, 1.5, 1.05], TOWER_H+0.3, "wall")
        b.g.cone("trim", [cx, TOWER_H+1.05, -cy], 0.82, 1.35, segments=4)
        b.g.sphere("trim", [cx, TOWER_H+2.5, -cy], 0.13, segments=8, rings=6)
    # projecting terra-cotta bay: five windows, two floors; studio five above
    b.box_at((2.8, ty1+0.18), [6.4, 5.2, 0.42], 8.35, "trim")
    for t in (0.16, 0.33, 0.5, 0.67, 0.84):
        b.window((tx0, ty1+0.4), (tx1, ty1+0.4), t, 0.72, 6.1, 7.95, transom=True, ref=tc)
        b.window((tx0, ty1+0.4), (tx1, ty1+0.4), t, 0.72, 8.7, 10.5, transom=True, ref=tc)
        b.window(tn[0], tn[1], t, 0.72, 12.9, 15.1, transom=True, ref=tc)
    for a, bb in (te, tw):  # similar studio groupings other tower facades
        for t in (0.3, 0.5, 0.7):
            b.window(a, bb, t, 0.72, 12.9, 15.1, transom=True, ref=tc)
            b.window(a, bb, t, 0.72, 8.7, 10.5, transom=True, ref=tc)
    # Latin cross aegis above studio windows + large cross on pediment
    b.rect(tn[0], tn[1], 0.5, 0.22, 15.35, 16.15, "trim", 0.1, tc)
    b.rect(tn[0], tn[1], 0.5, 0.72, 15.72, 15.9, "trim", 0.1, tc)
    b.box_at((2.8, ty1-0.2), [0.24, 1.7, 0.24], TOWER_H+0.75, "trim")
    b.box_at((2.8, ty1-0.2), [0.95, 0.24, 0.24], TOWER_H+1.05, "trim")
    # monumental Tudor-arch entrance, double doors, bay-width steps, crockets
    b.arch(tn[0], tn[1], 0.5, 3.5, 0.85, 4.9, ref=tc, mullion=True)
    b.door(tn[0], tn[1], 0.5, w=2.0, h0=0.85, h1=3.35, ref=tc, transom_h=0.0)
    b.steps(tn[0], tn[1], 0.5, w=5.6, top=0.85, nsteps=4, ref=tc)
    for sx in (tx0+0.55, tx1-0.55):
        b.box_at((sx, ty1+1.15), [0.55, 1.15, 0.55], 0.58, "trim")
        b.g.cone("trim", [sx, 1.15, -(ty1+1.15)], 0.34, 0.75, segments=6)

    # --- side / rear / courtyard fenestration (regular dormitory windows) ---
    b.side_windows((-25.7, -21.8), (-25.7, 17.4), (-17, 0))          # west outer
    b.side_windows((31.0, 19.6), (31.0, -5.1), (25, 7))              # east outer
    b.side_windows((-25.7, -21.8), (-9.3, -21.8), (-17, 0))          # west dorm south
    b.side_windows((31.0, -5.1), (18.7, -5.1), (25, 7))              # east dorm south
    b.side_windows((-9.3, -4.2), (-9.3, -21.8), (-17, -13))          # courtyard W dorm east
    b.side_windows((18.7, -3.2), (18.7, -5.1), (25, 7), spacing=2.0)
    # chapel: 3 monumental stained-glass Tudor windows each side, upper
    for a, bb, ref in [((11.3, -20.5), (11.3, -7.5), (3, -14)),
                       ((-4.9, -7.5), (-4.9, -20.5), (3, -14))]:
        for t in (0.22, 0.5, 0.78):
            b.arch(a, bb, t, 1.5, 5.9, 10.3, ref=ref, mullion=True)
            b.window(a, bb, t, 0.9, 2.85, 5.05, transom=True, ref=ref)
            b.window(a, bb, t, 0.9, 0.75, 1.95, ref=ref)
    b.side_windows((11.3, -24.0), (-4.9, -24.0), (3, -14), spacing=2.9)  # south end
    # remaining bottom courtyard balcony row, student wing east face
    b.box_at((-8.55, -13.0), [1.5, 0.18, 15.0], 3.15, "trim")
    for yy in range(-20, -5, 3):
        b.column((-7.95, float(yy)), 0.09, 0.0, 3.1, "trim")
    b.box_at((-7.85, -13.0), [0.09, 0.09, 15.0], 4.05, "accent")
    # small south additions: garage at Sisters wing, frame structure at center
    b.box_at((24.5, -7.6), [6.5, 3.1, 4.6], 1.55, "trim")
    b.box_at((24.5, -7.6), [6.9, 0.22, 5.0], 3.2, "roof")
    b.box_at((13.6, -20.5), [3.6, 3.0, 5.5], 1.5, "trim")
    b.box_at((13.6, -20.5), [4.0, 0.22, 5.9], 3.1, "roof")
    return b

def main():
    b = build()
    write_model(REF, "Ursuline Academy", GERS, b,
                [0.42, 0.24, 0.22, 1], [0.32, 0.31, 0.30, 1], [0.16, 0.20, 0.24, 1],
                MAIN_H, TOWER_H + 2.6,
                "Manual model from nomination Section 7 + photos; main parapet Overture 11.3m, "
                "6-story tower 17.4m (+2 stories, photo ratio, inferred), pinnacles/cross above; "
                "detached gymnasium not in footprint, not modeled.",
                texture="brick")

if __name__ == "__main__":
    main()
