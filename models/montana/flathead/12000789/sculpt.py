#!/usr/bin/env python3
"""MANUAL bespoke: Lockridge Medical Clinic (12000789), Whitefish, Frank Lloyd Wright.
Read S7 + Text-PDF Photos pp.26-33 (Photos PDF itself is not-digitized placeholder).
Evidence: 128-ft long, 5,000 sq ft, one-story, irregular footprint, in-line plan,
variegated orange brick, raked horizontal mortar, west facade to Central Ave,
64-ft floor-to-ceiling bank of 17 Philippine mahogany windows (now Cherokee red)
on projecting central bay off-center south, windows+entry doors wrap bay N/S sides,
white reverse-curve cementitious fascia, boxed eaves, shallow side-gable rubber
roof, elevated clerestory bank (W/N/S) supporting lapped dark-stained board rooftop
planter parapet (now HVAC), north bay 4 tall narrow windows, south bay 2 tall
windows + later picture window + roof extension on pole/planter sheltering SW entry,
north elevation windowless w/ shallow gable end white plywood, south elevation
picture window + drive-through canopy on 3 poles, east 3 bays: small window S,
canopied patio centre w/ brick posts + semicircular planter, vault addition NE.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is 40.4x63.8m (named 'Skyles
Building') vs nominated 128ft=39m long building; polygon evidently merges later
additions/neighbours. Model is evidence form 39m long centred in polygon; large
N/E/S portions of polygon left empty. Height: eave 3.6m, planter top 6.4m by
photo proportion (one story + clerestory/planter); ML 7.59m not used as eave.
Local: x east, y north. West facade x<0. Central bay y -12..8 projects to x=-7;
N/S wings west face x=-3; east face x=8.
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
 {'gersId':'42a1449a-1765-423d-9ef9-febbe2402272','version':3,
  'outline':[[-114.3374413,48.4109494],[-114.3369007,48.4109474],[-114.3368996,48.4110436],[-114.3368943,48.4115232],[-114.3373178,48.4115246],[-114.3373193,48.4113919],[-114.3374317,48.4113925],[-114.3374349,48.4111064],[-114.3372874,48.4111056],[-114.3372881,48.4110387],[-114.3374403,48.4110395],[-114.3374413,48.4109494]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "12000789", "42a1449a-1765-423d-9ef9-febbe2402272"
EAVE, TOTAL = 3.6, 6.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # massing blocks: (x0,x1,y0,y1)
    blocks = [(-3, 8, 8, 19.5),      # north wing
              (-7, 8, -12, 8),       # central projecting bay
              (-3, 8, -19.5, -12)]   # south wing
    for (x0, x1, y0, y1) in blocks:
        for a, bb in [([x0, y0], [x0, y1]), ([x0, y1], [x1, y1]),
                      ([x1, y1], [x1, y0]), ([x1, y0], [x0, y0])]:
            B.wall(a, bb, EAVE, "wall", 0, 0)
            B.strip(a, bb, EAVE-0.42, EAVE-0.08, "trim", 0.38)   # white reverse-curve fascia band
            B.strip(a, bb, 0, 0.25, "trim", 0.05)                 # concrete base
        # shallow side-gable roof, ridge N-S, wide overhang
        B.gable(x0, x1, y0, y1, EAVE-0.05, EAVE+0.55, axis="y", mat="roof", over=0.55, gable_mat="trim")
    # --- west facade: 17-window floor-to-ceiling bank on central bay
    west = ([-7, -12], [-7, 8])
    for i in range(17):
        t = (i + 0.5) / 17
        # Cherokee-red framed tall light; trim=False so no cream frame, red mullion via accent panel
        B.rect(west[0], west[1], t, 0.92, 0.18, 3.05, mat="accent", trim=False, mullions=0)
        B.poly(west[0], west[1], t, 0.10, [(-.5, 0.18), (.5, 0.18), (.5, 3.05), (-.5, 3.05)], "roof", 0.09)
    # semicircular brick planters in front of centre windows (replacing sphere planter)
    for y in (-4.5, 0.5):
        g.cylinder("wall", [-7.75, 0, -y], 0.85, 0.55, segments=14)
    # bay N/S wrap sides: windows flanking entry doors
    for seg, door_t in [(([-7, 8], [-3, 8]), 0.5), (([-3, -12], [-7, -12]), 0.5)]:
        B.door(seg[0], seg[1], door_t, w=1.0, h0=0.1, h1=2.6, transom=False)
        for t in (0.18, 0.82):
            B.rect(seg[0], seg[1], t, 0.8, 0.25, 2.9, mat="accent", trim=False, mullions=0)
    # north wing west: 4 evenly spaced tall narrow windows
    nw = ([-3, 8], [-3, 19.5])
    for i in range(4):
        B.rect(nw[0], nw[1], (i+0.5)/4, 0.75, 0.45, 2.95, mat="accent", trim=False, mullions=0)
    # south wing west: 2 tall windows + later picture window between
    sw = ([-3, -19.5], [-3, -12])
    for t in (0.22, 0.78):
        B.rect(sw[0], sw[1], t, 0.75, 0.45, 2.95, mat="accent", trim=False, mullions=0)
    B.rect(sw[0], sw[1], 0.5, 1.7, 0.8, 2.7, mat="accent", trim=False, mullions=1)
    # red Wright tile north of south-bay windows
    B.poly(sw[0], sw[1], 0.93, 0.32, [(-.5, 2.2), (.5, 2.2), (.5, 2.52), (-.5, 2.52)], "roof", 0.09)
    # late-1960s roof extension sheltering SW entry: slab on pole in brick planter
    g.quad("roof", P([-8.6, -12.6], 3.55), P([-2.6, -12.6], 3.55), P([-2.6, -17.5], 3.75), P([-8.6, -17.5], 3.75), u=3, v=2, normal=[0, 1, 0])
    B.strip([-8.6, -17.5], [-8.6, -12.6], 3.18, 3.55, "trim", 0)
    B.column(-8.2, -17.0, 0.55, 3.55, r=0.07, mat="accent")
    g.cylinder("wall", [-8.2, 0, 17.0], 0.55, 0.55, segments=12)
    # --- clerestory + rooftop planter atop central bay (west portion)
    cx0, cx1, cy0, cy1 = -6.4, -0.8, -7.5, 3.5
    for a, bb in [([cx0, cy0], [cx0, cy1]), ([cx0, cy1], [cx1, cy1]),
                  ([cx1, cy1], [cx1, cy0]), ([cx1, cy0], [cx0, cy0])]:
        B.wall(a, bb, 5.25, "accent", 4.05, 0)          # clerestory glass band
        # vertical mullions
        L = math.hypot(bb[0]-a[0], bb[1]-a[1]); n = max(2, int(L/1.15))
        for i in range(n+1):
            B.poly(a, bb, i/n, 0.09, [(-.5, 4.05), (.5, 4.05), (.5, 5.25), (-.5, 5.25)], "roof", 0.06)
    # dark lapped-board planter parapet, slightly larger, flat cap w/ HVAC hint
    px0, px1, py0, py1 = -6.9, -0.3, -8.2, 4.2
    for a, bb in [([px0, py0], [px0, py1]), ([px0, py1], [px1, py1]),
                  ([px1, py1], [px1, py0]), ([px1, py0], [px0, py0])]:
        B.wall(a, bb, TOTAL, "roof", 5.25, 0)
        for h in (5.55, 5.9, 6.2):
            B.strip(a, bb, h, h+0.07, "accent", 0.03)   # lapped board shadow lines
    B.box("roof", px0, px1, py0, py1, TOTAL-0.1, TOTAL)
    B.box("trim", -4.6, -2.4, -3.5, 0.5, TOTAL, TOTAL+0.0)  # flush HVAC cap (no extra height)
    # --- north elevation: windowless, white plywood gable already trim; fascia done
    # --- south elevation: picture window + drive-through canopy on 3 poles
    south = ([8, -19.5], [-3, -19.5])
    B.rect(south[0], south[1], 0.62, 2.2, 0.9, 2.7, mat="accent", trim=False, mullions=1)
    # canopy extending south, shallow gable, dark board fascia bands
    g.quad("roof", P([-2.5, -19.5], 3.5), P([7.5, -19.5], 3.5), P([7.5, -25.5], 3.3), P([-2.5, -25.5], 3.3), u=4, v=2, normal=[0, 1, 0])
    for h in (2.95, 3.15, 3.35):
        B.strip([7.5, -25.5], [-2.5, -25.5], h, h+0.12, "roof", 0)
    for x in (-1.5, 2.5, 6.5):
        B.column(x, -25.0, 0, 3.3, r=0.08, mat="accent")
    B.box("trim", 1.9, 3.1, -25.5, -19.8, 0, 0.18)      # concrete median between lanes
    # --- east elevation: small window S, canopied patio centre, vault addition NE
    east_s = ([8, -12], [8, -19.5])
    B.rect(east_s[0], east_s[1], 0.85, 0.8, 1.4, 2.4, mat="accent", trim=False, mullions=0)
    # patio canopy east of central bay on brick posts + semicircular planter
    g.quad("roof", P([8, -8], 3.45), P([8, 4], 3.45), P([11.2, 4], 3.25), P([11.2, -8], 3.25), u=4, v=2, normal=[0, 1, 0])
    for h in (2.9, 3.08, 3.26):
        B.strip([11.2, -8], [11.2, 4], h, h+0.1, "roof", 0)
    for y in (-7.6, -2, 3.6):
        B.column(10.9, y, 0, 3.25, r=0.22, mat="wall", square=True)
    g.cylinder("wall", [9.8, 0, 2.0], 1.1, 0.55, segments=14)
    east_c = ([8, 8], [8, -12])
    B.door(east_c[0], east_c[1], 0.5, w=1.1, h0=0.1, h1=2.6, transom=False)
    # vault addition extending east from north bay, half its length
    vx0, vx1, vy0, vy1 = 8, 11.5, 9.5, 15.5
    for a, bb in [([vx1, vy0], [vx1, vy1]), ([vx1, vy1], [vx0, vy1]), ([vx0, vy0], [vx1, vy0])]:
        B.wall(a, bb, 3.3, "wall", 0, 0)
        B.strip(a, bb, 2.9, 3.22, "trim", 0.18)
    B.gable(vx0, vx1, vy0, vy1, 3.25, 3.7, axis="y", mat="roof", over=0.5, gable_mat="trim")
    B.rect([vx0, vy0], [vx1, vy0], 0.5, 0.7, 0.5, 2.9, mat="accent", trim=False, mullions=0)
    B.rect([vx1, vy1], [vx0, vy1], 0.5, 0.7, 0.5, 2.9, mat="accent", trim=False, mullions=0)
    east_n = ([8, 19.5], [8, 15.5])
    for t in (0.3, 0.75):
        B.rect(east_n[0], east_n[1], t, 0.7, 0.5, 2.9, mat="accent", trim=False, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lockridge Medical Clinic", GERS, B,
        [0.78, 0.47, 0.28, 1], [0.40, 0.33, 0.27, 1], [0.16, 0.20, 0.22, 1], EAVE, TOTAL,
        "Manual bespoke from S7 + Text-PDF Photos pp.26-33 viewed (Photos PDF not digitized). "
        "128ft one-story orange-brick Wright clinic: projecting central bay w/ 17-window Cherokee-red bank, "
        "white reverse-curve fascia, shallow side-gable roof, clerestory + dark board rooftop planter 6.4m, "
        "drive-through canopy S, patio+vault addition E. MAJOR footprint mismatch: Overture polygon 40x64m "
        "merges additions/neighbours vs 39m nominated building; evidence form centred in polygon. No generator, no photo textures.",
        texture="brick")
