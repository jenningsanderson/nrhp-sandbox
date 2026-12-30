#!/usr/bin/env python3
"""MANUAL bespoke model: Ursuline Convent of the Sacred Heart (92000115),
1411 Leighton Blvd, Miles City. Read Section 7 + continuation p.1 from
.cache-nrhp-text/92000115.txt and viewed Photos PDF all 8 pp. (p.1 east,
p.3 south, p.5 north, p.7 west; captions interleaved). Cache-first, no fetch.
Evidence: imposing 3-story red brick (common bond) on raised battered
rock-faced sandstone foundation, gently-pitched hipped asphalt roof, raised
stone quoins, 1-over-1 windows in ones/twos/threes, round-arched/Palladian/
rectangular openings. South main pavilion 2.5 stories: triangular stucco
pediment with dentils + sash (ex-oxeye), four tall Ionic wood columns (painted
pink) on square bases, round-arched recessed entrance, paired oak doors,
diamond transom/sidelights, stone steps; narrow paired windows flank entry,
Palladian windows either side, eight single upper windows heads at cornice.
West round central tower, basement entry, 3 round-headed first-story windows,
portal windows, third-story small-window row, conical roof over dentilled
cornice. East single-story round enclosed wood porch, engaged Ionic columns,
bead-board, flat roof. North: two square corner towers framing rear entry +
second-story balcony, fanlight, small gabled dormer with Palladian window,
pair of stout corbelled interior chimneys.
Footprint 28.1x20.1 m rectangle + south pavilion projection matches; round
west tower / east porch are simplified out of the OSM polygon and are added
from text+photos (flagged). Heights: eave 8.0 m inferred (raised basement +
2 main floors, upper heads at cornice; Overture ML 7.33 m low), hip ridge
11.1 m, pediment 10.7 m, tower cone apex 12.3 m. No photo textures.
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
 {'gersId':'e0a5521c-d3fe-4a8e-a72b-77213ce6666b','version':2,
  'outline':[[-105.8426093,46.4122683],[-105.8429746,46.4122687],[-105.8429749,46.4121167],[-105.8428718,46.4121165],[-105.8428718,46.412087],[-105.8427139,46.4120868],[-105.8427139,46.4121149],[-105.8426096,46.4121148],[-105.8426093,46.4122683]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "92000115", "e0a5521c-d3fe-4a8e-a72b-77213ce6666b"
EAVE, RIDGE = 8.0, 11.1
X0, X1, Y0, Y1 = -14.0, 14.0, -7.7, 9.2   # main body; south pavilion y to -10.9
REFC = (0.0, 0.75)

class B(Builder):
    def hip_roof(self, x0, x1, y0, y1, eave, top, inset_x, mat="roof", over=0.45):
        x0 -= over; x1 += over; y0 -= over; y1 += over
        ry = (y0 + y1) / 2
        rx0, rx1 = x0 + inset_x, x1 - inset_x
        quads = [(([x0, y0], eave), ([x1, y0], eave), ([rx1, ry], top), ([rx0, ry], top)),
                 (([x1, y1], eave), ([x0, y1], eave), ([rx0, ry], top), ([rx1, ry], top))]
        for a, bb, c, d in quads:
            self.g.quad(mat, P(a[0], a[1]), P(bb[0], bb[1]), P(c[0], c[1]), P(d[0], d[1]), u=4, v=2)
        self.g.triangle(mat, P([x1, y0], eave), P([x1, y1], eave), P([rx1, ry], top))
        self.g.triangle(mat, P([x0, y1], eave), P([x0, y0], eave), P([rx0, ry], top))
    def gable_dormer(self, cx, cy, facing, w=2.2, h0=8.35, h1=10.15):
        """Small gabled dormer; facing = outward unit (dx,dy)."""
        dx, dy = facing
        px, py = -dy, dx
        front = (cx + dx*0.55, cy + dy*0.55)
        back = (cx - dx*1.15, cy - dy*1.15)
        a = (front[0] - px*w/2, front[1] - py*w/2)
        bb = (front[0] + px*w/2, front[1] + py*w/2)
        # cheeks + front wall
        self.wall(a, bb, h1-0.55, "wall", h0, 0.0, (cx-dx*3, cy-dy*3))
        for s in (-1, 1):
            p0 = (front[0] + px*s*w/2, front[1] + py*s*w/2)
            p1 = (back[0] + px*s*w/2, back[1] + py*s*w/2)
            self.g.quad("wall", P(list(p0), h0), P(list(p1), h0),
                        P(list(p1), h1-0.4), P(list(p0), h1-0.4))
        # gable roof slopes + pediment triangle
        ridge_f = (front[0], front[1]); ridge_b = (back[0], back[1])
        for s in (-1, 1):
            e0 = (front[0] + px*s*(w/2+0.25), front[1] + py*s*(w/2+0.25))
            e1 = (back[0] + px*s*(w/2+0.25), back[1] + py*s*(w/2+0.25))
            self.g.quad("roof", P(list(e0), h1-0.55), P(list(e1), h1-0.55),
                        P(list(ridge_b), h1+0.35), P(list(ridge_f), h1+0.35), u=2, v=1)
        self.g.triangle("trim", P(list(a), h1-0.55), P(list(bb), h1-0.55),
                        P([front[0], front[1]], h1+0.3))
        self.arch(a, bb, 0.5, 1.05, h0+0.25, h1-0.35, ref=(cx-dx*3, cy-dy*3), mullion=True)
    def quoins(self, cx, cy):
        for i in range(7):
            h = 1.55 + i*0.92
            s = 0.6 if i % 2 else 0.46
            self.box_at((cx, cy), [s, 0.62, s], h, "trim")

def build():
    pts, _ = footprint(GERS)
    b = B(pts)
    # main body: sandstone foundation, red brick above, cornice + dentils
    for a, bb in [((X0, Y0), (X1, Y0)), ((X1, Y0), (X1, Y1)),
                  ((X1, Y1), (X0, Y1)), ((X0, Y1), (X0, Y0))]:
        b.wall(a, bb, 1.35, "roof", 0.0, 0.10, REFC)       # rock-faced sandstone
        b.strip(a, bb, 1.35, 1.55, "trim", 0.14, REFC)     # watertable
        b.wall(a, bb, EAVE, "wall", 1.35, 0.0, REFC)
        b.strip(a, bb, EAVE-0.42, EAVE-0.12, "trim", 0.16, REFC)
        b.dentils(a, bb, EAVE-0.72, REFC, spacing=0.5)
    for cx, cy in [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]:
        b.quoins(cx, cy)
    b.hip_roof(X0, X1, Y0, Y1, EAVE, RIDGE, inset_x=7.5)
    # chimneys: pair of stout interior stacks, corbelled caps
    for cx in (-7.5, 7.5):
        b.box_at((cx, 5.6), [1.05, 2.6, 1.05], RIDGE-0.55, "wall")
        b.box_at((cx, 5.6), [1.3, 0.32, 1.3], RIDGE+0.62, "trim")
        b.box_at((cx, 5.6), [0.8, 0.3, 0.8], RIDGE+0.9, "accent")

    south = ((X0, Y0), (X1, Y0)); north = ((X1, Y1), (X0, Y1))
    east = ((X1, Y0), (X1, Y1)); west = ((X0, Y1), (X0, Y0))
    # south: eight upper singles; Palladian windows either side of pavilion
    for x in (-12.2, -9.6, -6.4, -3.4, 3.4, 6.4, 9.6, 12.2):
        b.window(south[0], south[1], (x-X0)/28, 0.95, 5.55, 7.55, transom=False, ref=REFC)
    for cx in (-10.9, 10.9):  # Palladian: arched center + narrow sidelights
        t = (cx-X0)/28
        b.arch(south[0], south[1], t, 1.25, 2.35, 4.85, ref=REFC, mullion=True)
        for s in (-1, 1):
            b.window(south[0], south[1], t + s*1.25/28, 0.72, 2.35, 4.35, ref=REFC)
        b.window(south[0], south[1], t, 1.1, 0.35, 1.15, ref=REFC)  # basement
    # north: uniform singles both floors, rear entry + fanlight + balcony
    for x in (-11.5, -8.5, -5.5, 5.5, 8.5, 11.5):
        t = (X1-x)/28
        b.window(north[0], north[1], t, 0.95, 5.55, 7.55, ref=REFC)
        b.window(north[0], north[1], t, 0.95, 2.5, 4.7, ref=REFC)
        b.window(north[0], north[1], t, 0.85, 0.35, 1.15, ref=REFC)
    b.door(north[0], north[1], 0.5, w=1.25, h0=1.35, h1=3.75, ref=REFC, transom_h=0.5)
    b.arch(north[0], north[1], 0.5, 1.7, 4.55, 5.9, ref=REFC, mullion=True)  # fanlight
    b.steps(north[0], north[1], 0.5, w=2.2, top=1.35, nsteps=4, ref=REFC)
    # second-story balcony between square corner towers
    b.box_at((0, Y1+0.75), [7.6, 0.18, 1.5], 4.42, "trim")
    b.box_at((0, Y1+1.45), [7.6, 0.08, 0.08], 5.35, "accent")
    for xx in range(-3, 4):
        b.column((float(xx)*1.15, Y1+1.45), 0.045, 4.5, 5.35, "accent")
    for cx in (-12.6, 12.6):  # square north corner towers, shallow projection
        b.box_at((cx, Y1+0.35), [2.9, EAVE, 0.85], EAVE/2, "wall")
        b.box_at((cx, Y1+0.35), [3.15, 0.4, 1.05], EAVE-0.2, "trim")
        for h0, h1 in [(5.55, 7.55), (2.5, 4.7), (0.35, 1.15)]:
            b.window((cx+1.45, Y1+0.79), (cx-1.45, Y1+0.79), 0.5, 0.95, h0, h1, ref=REFC)
    b.gable_dormer(0.0, 6.9, (0, 1), w=2.7, h0=8.3, h1=10.35)          # north dormer, Palladian
    b.gable_dormer(12.9, 0.75, (1, 0), h0=8.55, h1=10.35)        # east dormer (photo p.1)
    b.gable_dormer(-12.9, 0.75, (-1, 0), h0=8.55, h1=10.35)      # west dormer (photo p.7 roof)
    # east/west side windows symmetric around tower/porch
    for a, bb in (east, west):
        for t in (0.16, 0.84):
            b.window(a, bb, t, 0.95, 5.55, 7.55, ref=REFC)
            b.window(a, bb, t, 0.95, 2.5, 4.7, ref=REFC)
            b.window(a, bb, t, 0.85, 0.35, 1.15, ref=REFC)

    # --- south pavilion: pediment on four tall Ionic columns ---
    py = -10.55  # column line; footprint projection to y=-10.9
    b.box_at((0, -9.3), [12.1, 1.25, 3.3], 0.62, "roof")        # porch deck/base
    b.steps((-2, -10.95), (2, -10.95), 0.5, w=3.0, top=1.25, nsteps=4, ref=REFC)
    for cx in (-5.15, -1.75, 1.75, 5.15):
        b.box_at((cx, py), [0.95, 1.15, 0.95], 1.82, "trim")    # large square base
        b.column((cx, py), 0.27, 2.4, 7.55, "trim", seg=14)     # Ionic column (pink paint -> trim)
        b.box_at((cx, py), [0.85, 0.3, 0.85], 7.68, "trim")     # capital
    b.box_at((0, py), [12.3, 0.55, 0.95], 8.05, "trim")         # entablature
    # triangular stucco pediment with dentils + sash window
    b.g.triangle("trim", P([-6.15, py-0.35], 8.32), P([6.15, py-0.35], 8.32), P([0, py-0.35], 10.7))
    b.g.triangle("trim", P([6.15, py+1.5], 8.32), P([-6.15, py+1.5], 8.32), P([0, py+1.5], 10.7))
    for s in (-1, 1):
        b.g.quad("roof", P([s*6.4, py-0.55], 8.35), P([s*6.4, py+1.7], 8.35),
                 P([0, py+1.7], 10.85), P([0, py-0.55], 10.85), u=3, v=1)
    b.dentils((-6.15, py-0.35), (6.15, py-0.35), 8.02, REFC, spacing=0.48)
    b.window((-6.15, py-0.38), (6.15, py-0.38), 0.5, 1.0, 8.75, 10.0, ref=REFC)
    # recessed round-arched entrance + narrow paired windows flanking
    b.arch(south[0], south[1], 0.5, 2.3, 1.25, 4.95, ref=REFC, mullion=True)
    b.door(south[0], south[1], 0.5, w=1.7, h0=1.25, h1=3.85, ref=REFC, transom_h=0.55)
    for cx in (-3.55, 3.55):
        for s in (-0.42, 0.42):
            b.window(south[0], south[1], (cx+s-X0)/28, 0.68, 2.45, 4.6, ref=REFC)
        b.window(south[0], south[1], (cx-X0)/28, 0.9, 0.35, 1.15, ref=REFC)

    # --- west round tower with conical roof (added; polygon simplified) ---
    tcx, tcy, tr = X0-0.55, 0.75, 2.35
    b.g.cylinder("roof", [tcx, 0, -tcy], tr+0.12, 1.35, segments=20)
    b.g.cylinder("wall", [tcx, 1.35, -tcy], tr, EAVE-1.35+0.55, segments=20)
    b.g.cylinder("trim", [tcx, EAVE+0.35, -tcy], tr+0.28, 0.42, segments=20)
    b.g.cone("roof", [tcx, EAVE+0.72, -tcy], tr+0.28, 3.05, segments=20)
    b.g.sphere("trim", [tcx, EAVE+3.85, -tcy], 0.16, segments=8, rings=6)
    for ang_deg, kind in [(-38, "arch"), (0, "arch"), (38, "arch")]:
        ang = math.radians(180+ang_deg)
        px, py2 = tcx+math.cos(ang)*(tr+0.03), tcy+math.sin(ang)*(tr+0.03)
        # tangent face segment for window placement
        tx, ty = -math.sin(ang), math.cos(ang)
        a = (px-tx*0.8, py2-ty*0.8); bb = (px+tx*0.8, py2+ty*0.8)
        b.arch(a, bb, 0.5, 0.78, 2.55, 4.45, ref=(tcx, tcy), mullion=False)
        b.window(a, bb, 0.5, 0.62, 5.35, 6.35, ref=(tcx, tcy))       # portal
        b.window(a, bb, 0.5, 0.62, 6.95, 7.85, ref=(tcx, tcy))       # third-story row
    b.door((tcx-0.7, tcy+tr), (tcx+0.7, tcy+tr), 0.5, w=0.95, h0=0.15, h1=1.3,
           ref=(tcx, tcy), transom_h=0.0)  # basement entry approx. at tower base

    # --- east round enclosed porch (added; polygon simplified) ---
    ecx, ecy, er = X1+0.45, 0.75, 2.05
    b.g.cylinder("trim", [ecx, 0, -ecy], er, 3.85, segments=18)   # bead-board wood
    b.g.cylinder("roof", [ecx, 3.85, -ecy], er+0.3, 0.28, segments=18)
    for ang_deg in (-42, 0, 42):
        ang = math.radians(ang_deg)
        px, py2 = ecx+math.cos(ang)*(er+0.03), ecy+math.sin(ang)*(er+0.03)
        tx, ty = -math.sin(ang), math.cos(ang)
        a = (px-tx*0.75, py2-ty*0.75); bb = (px+tx*0.75, py2+ty*0.75)
        if ang_deg == 0:
            b.door(a, bb, 0.5, w=1.05, h0=0.55, h1=2.85, ref=(ecx, ecy), transom_h=0.6)
        else:
            b.window(a, bb, 0.5, 0.85, 1.35, 3.15, ref=(ecx, ecy))
            b.column((px, py2), 0.13, 0.55, 3.8, "trim")  # engaged Ionic
    b.steps((ecx+er-0.6, ecy-1.0), (ecx+er-0.6, ecy+1.0), 0.5, w=1.7, top=0.55,
            nsteps=3, ref=(ecx, ecy))
    return b

def main():
    b = build()
    write_model(REF, "Ursuline Convent of the Sacred Heart", GERS, b,
                [0.52, 0.27, 0.21, 1], [0.38, 0.35, 0.33, 1], [0.17, 0.21, 0.25, 1],
                EAVE, EAVE+4.0,
                "Manual model from nomination Section 7 + photos; eave 8.0m inferred "
                "(ML 7.33m low), hip ridge 11.1m, west tower cone apex ~12.5m; round "
                "west tower/east porch added from text+photos (OSM polygon simplified).",
                texture="brick")

if __name__ == "__main__":
    main()
