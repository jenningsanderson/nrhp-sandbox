#!/usr/bin/env python3
# 86003674 Lincoln Community Hall, Highway 200, Lincoln -- MANUAL bespoke
# sculpt, Lewis & Clark test group A. Evidence read/viewed: nomination
# Section 7 + Photos (Sep 1986, NE/NW/SE/SW views). One-story octagonal log
# building, eight-sided conical roof, each side 24 ft with horizontally
# sliding two six-light window, unhewn peeled logs painted dull red, cement
# foundation, south main entrance double doors under small gable-roofed
# board-and-batten vestibule, 1920 gable-roofed log addition at back (north),
# wood-frame/clapboard wing east (1960s stage/storage), small sheds east/west,
# asphalt shingles over wood shingles.
# Footprint-rooted on candidate GERS de7c1e34-ce3c-4db5-abdd-3cce4c803233,
# 13.1 m, score 30.0, bbox 32.2x21.3 m area 541 m2, height 4.20 m.
# MISMATCH LABELLED: candidate polygon is a rectangularised/merged blob --
# no octagon in the polygon. Form (octagon + east wing + rear addition) is
# from nomination/photos, rooted in candidate extent/orientation/road side
# (entrance south to MT 200). Octagon across-flats 17.6 m from 24 ft sides.
import math, sys
sys.path.insert(0, 'pipeline/manual')
from _lewis_clark_a_builder import B, finish, ROOT
from _oregon_tranche1_helpers import panels, gable_prism, rect, shed

REF = '86003674'; GERS = 'de7c1e34-ce3c-4db5-abdd-3cce4c803233'
b = B(REF, wall=(0.50, 0.30, 0.22), roof=(0.36, 0.33, 0.30),
      trim=(0.90, 0.87, 0.80), accent=(0.16, 0.20, 0.24))
b.colors['brick'] = (0.44, 0.26, 0.19)   # darker log courses
b.colors['stone'] = (0.60, 0.58, 0.55)
b.colors['door'] = (0.30, 0.22, 0.16)
b.colors['roof2'] = (0.44, 0.40, 0.36)

# --- octagon: flat sides N/S/E/W, side 7.32 m, apothem 8.83 m ---
cx, cy, ap = 0.0, 0.0, 8.83
R = ap / math.cos(math.radians(22.5))
oct_pts = [[cx + R*math.cos(math.radians(22.5 + 45*i)),
            cy + R*math.sin(math.radians(22.5 + 45*i))] for i in range(8)]
EAVE, APEX = 3.45, 11.3  # render1 fix: conical roof much steeper in photos
b.walls(EAVE, mat='wall', pts=oct_pts)
# horizontal log courses
for h in (0.55, 1.15, 1.75, 2.35, 2.95):
    big = [[cx + (p[0]-cx)*1.012, cy + (p[1]-cy)*1.012] for p in oct_pts]
    b.walls(h+0.14, h, 'brick', big)
b.walls(0.5, 0.0, 'stone', [[cx+(p[0]-cx)*1.02, cy+(p[1]-cy)*1.02] for p in oct_pts])
# eight-sided conical roof with eave overhang
roof_pts = [[cx + (p[0]-cx)*1.07, cy + (p[1]-cy)*1.07] for p in oct_pts]
apex = [cx, APEX, -cy]
for i in range(8):
    b.tri('roof' if i % 2 == 0 else 'roof2', b.P(roof_pts[i], EAVE), b.P(roof_pts[(i+1) % 8], EAVE), apex)  # facet shading
b.box('trim', cx, cy, APEX-0.15, APEX+0.35, 0.22, 0.22)  # finial

# windows: one horizontal sliding window per side (south = entrance side)
saved_pts, saved_c = b.pts, (b.cx, b.cy)
b.pts, b.cx, b.cy = oct_pts, cx, cy
for i in range(8):
    a, c = b.edges()[i]
    n, _ = b.outward(a, c)
    if n[1] < -0.9:
        continue  # south side: vestibule/doors instead
    panels(b, i, 1, 1.45, 2.35, w=1.9)
b.pts, (b.cx, b.cy) = saved_pts, saved_c

# south entrance vestibule, gable-roofed board-and-batten
vx, vy = cx, cy - ap - 0.85
b.box('brick', vx, vy, 0, 3.05, 3.4, 2.1)
gable_prism(b, vx, vy, 3.7, 2.4, 3.05, 4.25, axis='y')
b.box('door', vx-0.55, vy-1.0, 0, 2.25, 0.95, 0.16)
b.box('door', vx+0.55, vy-1.0, 0, 2.25, 0.95, 0.16)

# --- 1920 rear (north) log addition, gable roof ---
rx0, rx1, ry0, ry1 = -8.5, 1.5, 6.0, 11.3
b.walls(3.0, mat='wall', pts=rect((rx0+rx1)/2, (ry0+ry1)/2, rx1-rx0, ry1-ry0))
gable_prism(b, (rx0+rx1)/2, (ry0+ry1)/2, rx1-rx0, ry1-ry0, 3.0, 4.7, axis='x')
# --- east clapboard wing (stage/storage), long, gable roof ---
ex0, ex1, ey0, ey1 = 7.5, 17.5, -6.5, 6.0
b.walls(3.1, mat='brick', pts=rect((ex0+ex1)/2, (ey0+ey1)/2, ex1-ex0, ey1-ey0))
gable_prism(b, (ex0+ex1)/2, (ey0+ey1)/2, ex1-ex0, ey1-ey0, 3.1, 5.0, axis='x')
# west shed addition
wx0, wx1, wy0, wy1 = -14.6, -8.2, -5.0, 3.5
b.walls(2.6, mat='brick', pts=rect((wx0+wx1)/2, (wy0+wy1)/2, wx1-wx0, wy1-wy0))
shed(b, (wx0+wx1)/2, (wy0+wy1)/2, wx1-wx0+0.4, wy1-wy0+0.4, 3.3, 2.6, 1, 0)
# wing windows
for x in (10.5, 13.5, 16.0):
    b.box('trim', x, ey0-0.08, 1.35, 2.35, 1.7, 0.16)
    b.box('glass', x, ey0-0.16, 1.45, 2.25, 1.5, 0.16)
for x in (-6.0, -2.0):
    b.box('trim', x, ry1+0.08, 1.35, 2.25, 1.6, 0.16)
    b.box('glass', x, ry1+0.16, 1.45, 2.15, 1.4, 0.16)

# JUDGE FIX: white door frame on vestibule (photos) before demotion.
b.box('trim', vx, vy-1.06, 0, 2.45, 2.35, 0.14)
b.box('door', vx-0.55, vy-1.14, 0, 2.25, 0.95, 0.14)
b.box('door', vx+0.55, vy-1.14, 0, 2.25, 0.95, 0.14)
# JUDGE DEMOTION to held: candidate polygon (32.2x21.3 m, area 541 m2) has no
# octagon; a 24-ft-side octagon is 17.7 m across flats, leaving <3.7 m of the
# 21.3 m depth for south vestibule + 1920 rear addition combined, and the
# modelled octagon south/west walls overhang the polygon (south wall y=-8.8
# vs polygon y=-5.2 west of the vestibule notch). Form is nomination-true but
# not footprint-rooted; publishing as this GERS would mis-site the hall.
b.held_extras = {'nrhpRef': REF, 'overtureBuildingId': None, 'held': True,
                 'heldReason': 'footprint polygon contains no octagon and cannot contain 17.7 m octagon + vestibule + rear addition; needs footprint split/rematch in latest Overture'}
out = ROOT / 'conflation/lewis-clark-test/held' / f'{REF}.gltf'
finish(b, out, sys.argv[1] if len(sys.argv) > 1 else f'{REF}-render2.png',
       az=float(sys.argv[2]) if len(sys.argv) > 2 else 315)
