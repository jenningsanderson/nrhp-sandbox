#!/usr/bin/env python3
"""MANUAL bespoke: Forsman House (87001233), Bridger, 1907.
Read inventory S7 + Photos p.1 (looking SW) and p.3 (looking NE) zoomed
(4pp, captions pp.2,4). Evidence: 1.5-story gambrel house, coursed
rock-faced sandstone block 1st floor (raised tooled mortar), wood-frame
2nd with diamond-cut shingles in gambrel ends of large dormers, stone
porch apron/supports, porch spans front (north) facade and apparently
supported a balcony (2nd-story north door), rear porch enclosed c.1948
vertical siding/small casements, two-story hipped square bay west with
band of three 1/1 + narrow sidelights both floors, other windows singly
1/1, cottage windows flank front doorway, two interior corbelled brick
chimneys centre roof. 1270 sq ft + 414 enclosed porch.
Footprint ML-only (no OSM): main block x-3.7..4.8,y-3.9..9.8 (~1270sf)
+ west bay protrusion x-6.8,y1.9..6.25 + enclosed rear porch south
strip y-10.5..-3.9 (~414sf) -- matches text areas; front porch built
proud north (photo). Overture ML height 4.47m is mid-gambrel.
Plan x=east y=north m. No generator, no photo textures.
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
 {'gersId':'417e47f0-b142-48be-a3fb-ea43bbb9c791','version':4,
  'outline':[[-108.9087063,45.2930913],[-108.9086017,45.2930924],[-108.9086056,45.2932753],[-108.9087128,45.2932742],[-108.9087122,45.2932433],[-108.9087524,45.2932429],[-108.9087516,45.2932033],[-108.9087301,45.2932035],[-108.908729,45.2931507],[-108.9087075,45.2931509],[-108.9087063,45.2930913]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001233", "417e47f0-b142-48be-a3fb-ea43bbb9c791"
EAVE, RIDGE = 3.25, 7.9   # stone top / gambrel ridge (photo ratio)
MX0, MX1, MY0, MY1 = -3.7, 4.8, -3.9, 9.8   # main block

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # ---- stone first floor: main block walls (footprint-guided) ----
    main = [([MX0, MY1], [MX1, MY1]), ([MX1, MY1], [MX1, MY0]),
            ([MX1, MY0], [MX0, MY0]), ([MX0, MY0], [MX0, 1.9]),
            ([MX0, 6.25], [MX0, MY1])]
    for a, bb in main:
        B.wall(a, bb, 0.45, "roof", 0, 0.05)       # formed concrete/stone found.
        B.wall(a, bb, EAVE, "wall", 0.45, 0)
        B.strip(a, bb, EAVE-0.16, EAVE, "trim", 0.10)  # eave trim (photo)
    # ---- gambrel roof, ridge N-S: steep lower + shallow upper slopes ----
    def gambrel_side(x_eave, x_break, x_ridge):
        # quad strips along y, overhang ends
        y0, y1 = MY0-0.45, MY1+0.45
        B.roof_quad("roof", ([x_eave, y0], EAVE), ([x_eave, y1], EAVE),
                    ([x_break, y1], 6.05), ([x_break, y0], 6.05))
        B.roof_quad("roof", ([x_break, y0], 6.05), ([x_break, y1], 6.05),
                    ([x_ridge, y1], RIDGE), ([x_ridge, y0], RIDGE))
    gambrel_side(MX1+0.42, 3.35, 0.55)    # east
    gambrel_side(MX0-0.42, -2.25, 0.55)   # west
    # gambrel gable ends N/S: shingled (trim) pentagon panels
    for y in (MY1, MY0):
        prof = [(MX0, EAVE), (MX1, EAVE), (3.35, 6.05), (0.55, RIDGE), (-2.25, 6.05)]
        cen = [0.55, 5.2, -y]
        for i in range(len(prof)):
            x0, h0 = prof[i]; x1, h1 = prof[(i+1) % len(prof)]
            g.triangle("trim", cen, [x0, h0, -y], [x1, h1, -y],
                       normal=[0, 0, -1 if y > 0 else 1])
    # ---- large gambrel dormers E/W (diamond shingle ends = trim) ----
    def dormer(side):  # side +1 east, -1 west; centre y=3.2
        cx = side * 4.05 if side > 0 else -3.35
        x0, x1 = (3.1, 5.05) if side > 0 else (-4.35, -2.35)
        B.box("trim", x0, x1, 1.55, 4.85, 3.3, 5.55)
        # gambrel cap: steep sides + shallow top, ridge E-W
        B.roof_quad("roof", ([x0-0.25, 1.35], 5.55), ([x1+0.25, 1.35], 5.55),
                    ([x1+0.25, 2.25], 6.45), ([x0-0.25, 2.25], 6.45))
        B.roof_quad("roof", ([x1+0.25, 5.05], 5.55), ([x0-0.25, 5.05], 5.55),
                    ([x0-0.25, 4.15], 6.45), ([x1+0.25, 4.15], 6.45))
        B.roof_quad("roof", ([x0-0.25, 2.25], 6.45), ([x1+0.25, 2.25], 6.45),
                    ([x1+0.25, 4.15], 6.45), ([x0-0.25, 4.15], 6.45))
        face = ([x1, 1.55], [x1, 4.85]) if side > 0 else ([x0, 4.85], [x0, 1.55])
        fx = x1+0.03 if side > 0 else x0-0.03
        prof = [(1.55, 5.5), (4.85, 5.5), (4.15, 6.42), (2.25, 6.42)]
        for i in range(4):
            y_a, h_a = prof[i]; y_b, h_b = prof[(i+1) % 4]
            g.triangle("trim", [fx, 5.95, -3.2], [fx, h_a, -y_a], [fx, h_b, -y_b],
                       normal=[side, 0, 0])
        B.rect(face[0], face[1], 0.5, 1.05, 3.75, 5.9, mullions=0)
    dormer(+1); dormer(-1)
    # ---- two-story hipped square bay, west ----
    bx0, bx1, by0, by1 = -6.83, MX0, 1.87, 6.25
    for a, bb in [([bx0, by0], [bx0, by1]), ([bx0, by1], [bx1, by1]),
                  ([bx1, by0], [bx0, by0])]:
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.wall(a, bb, 5.55, "trim", EAVE, 0)       # shingled upper bay
        B.strip(a, bb, EAVE-0.14, EAVE, "trim", 0.09)
    B.hip(bx0, bx1+0.4, by0, by1, 5.62, 7.05, 1.5, mat="roof", over=0.35)
    wf = ([bx0, by0], [bx0, by1])
    for h0, h1 in [(1.05, 2.75), (3.65, 5.25)]:    # band of 3 + sidelights
        for t, w in [(0.16, 0.42), (0.36, 0.85), (0.56, 0.85), (0.76, 0.85), (0.93, 0.42)]:
            B.rect(wf[0], wf[1], t, w, h0, h1, mullions=0)
    for a, bb in [([bx0, by1], [bx1, by1]), ([bx1, by0], [bx0, by0])]:
        B.rect(a, bb, 0.5, 0.9, 1.05, 2.75); B.rect(a, bb, 0.5, 0.9, 3.65, 5.25)
    # ---- enclosed rear porch (south strip, c.1948 vertical siding) ----
    for i in (0, 8, 9):  # south + west-step footprint edges
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, 0.5, "wall", 0, 0.04)
        B.wall(a, bb, 2.75, "trim", 0.5, 0)
    B.wall([MX1, MY0], [MX1, -10.4], 2.75, "trim", 0, 0)   # east side
    B.hip(-3.4, 5.0, -10.6, -3.7, 2.85, 4.35, 3.1, mat="roof", over=0.35)
    sf = (pts[0], pts[1])
    B.door(sf[0], sf[1], 0.72, w=0.95, h0=0.15, h1=2.25, transom=False)
    for t in (0.22, 0.42): B.rect(sf[0], sf[1], t, 0.75, 1.25, 2.2, mullions=1)
    B.rect([MX1, MY0], [MX1, -10.4], 0.45, 0.8, 1.25, 2.2, mullions=1)
    B.door(pts[9], pts[0], 0.5, w=0.9, h0=0.15, h1=2.25, transom=False)
    # ---- front (north) porch: stone apron/supports, balcony door above ----
    pf = ([MX0, MY1], [MX1, MY1])
    B.box("wall", MX0-0.1, MX1+0.1, MY1, MY1+2.0, 0, 0.55)      # stone apron
    for x in (MX0+0.35, -0.6, 2.0, MX1-0.35):
        B.box("wall", x-0.26, x+0.26, MY1+1.55, MY1+2.05, 0.55, 2.95)
    B.box("roof", MX0-0.35, MX1+0.35, MY1-0.1, MY1+2.35, 2.95, 3.22)  # porch/balcony deck
    # balcony removed by 1987 photo: upper door opens onto porch deck only
    B.door(pf[0], pf[1], 0.52, w=1.05, h0=0.55, h1=2.75, transom=True)
    for t in (0.30, 0.74):  # cottage windows flanking doorway
        B.rect(pf[0], pf[1], t, 1.15, 1.15, 2.7, mullions=1)
    # north gable: balcony door + window (photo p.1); south gable 2 windows (p.3)
    B.door(pf[0], pf[1], 0.68, w=0.92, h0=3.25, h1=5.35, transom=False)
    B.rect(pf[0], pf[1], 0.34, 0.95, 3.85, 5.45, mullions=0)
    B.disc(pf[0], pf[1], 0.5, 0.42, 6.75, "accent", 0.08)        # gable vent
    sb = ([MX0, MY0], [MX1, MY0])
    for t in (0.36, 0.66): B.rect(sb[0], sb[1], t, 0.95, 3.85, 5.45, mullions=0)
    # ---- singly-placed 1/1 windows, stone floor ----
    ef = ([MX1, MY1], [MX1, MY0])
    for t in (0.14, 0.38, 0.86): B.rect(ef[0], ef[1], t, 0.95, 1.05, 2.75)
    B.door(ef[0], ef[1], 0.63, w=0.95, h0=0.15, h1=2.6, transom=False)  # east door p.1
    for (a, bb), ts in [(([MX0, 6.25], [MX0, MY1]), (0.5,)),
                      (([MX0, MY0], [MX0, 1.9]), (0.35, 0.75))]:
        for t in ts: B.rect(a, bb, t, 0.95, 1.05, 2.75)
    # ---- two corbelled brick chimneys on ridge ----
    for y in (7.6, -2.4):
        B.box("accent", 0.2, 0.92, y-0.36, y+0.36, 6.4, 8.75)
        B.box("accent", 0.12, 1.0, y-0.44, y+0.44, 8.45, 8.85)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Forsman House", GERS, B,
        [0.68, 0.60, 0.50, 1], [0.32, 0.30, 0.28, 1], [0.27, 0.21, 0.18, 1],
        EAVE, 8.85,
        "Manual bespoke from inventory S7+Photos pp.1,3: coursed sandstone "
        "1st floor, gambrel roof ridge N-S, large gambrel dormers E/W, "
        "2-story hipped west bay band windows, north porch/former balcony, "
        "enclosed rear porch south (c.1948), 2 brick chimneys 8.85m. Eave "
        "3.25m ridge 7.9m photo ratio (Overture ML 4.47m mid-roof). No "
        "generator, no photo textures.",
        texture="stone")
