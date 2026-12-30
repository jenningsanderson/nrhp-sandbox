#!/usr/bin/env python3
"""MANUAL bespoke: Margaret Block (84002447), 413-415 Central Ave, Great Falls, 1914.
Read S7 + Photos pp.1,3 (exteriors),5,7,9 (interior/historic streetscape);
captions pp.2,4. Evidence: three-story masonry Prairie Commercial, stone belt
course, wide window openings flat arches + stone sills + brick corbelling
beneath, soldier courses, corbelled parapet stone coping, pendant decorative
brickwork horizontal bands, central sidewalk entry oak double doors, two
first-floor storefronts (orig. 4 cast-iron pillars, amethyst-glass upper),
flat sheet-metal awning spanning front, small gable-roofed trunk-storage
structure on roof. Photo p.3 straight-on: 4 wide windows/floor upper with
narrow slit windows between, '1914 MARGARET 1914' stone band between floors,
corbelled cornice w/ pendants, raised parapet blocks, canopy + sign band,
2 storefronts flanking central double door.
Footprint: Overture rectangle 16.1m (S front) x 38.2m deep, party walls E/W.
Height: no Overture height (manifest 5.0m area-default rejected for 3 stories);
parapet 11.6m / raised blocks 12.25m by photo proportion, flagged.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'0e0cb1a1-1002-45d1-8069-2ec58293b7b2','version':1,
  'outline':[[-111.2998367,47.5057607],[-111.3000486,47.5057615],[-111.3000514,47.505417],[-111.2998395,47.5054163],[-111.2998367,47.5057607]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "84002447", "0e0cb1a1-1002-45d1-8069-2ec58293b7b2"
PARAPET = 11.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # footprint rect approx x -8.05..8.05, y -19.1..19.1; front = south y=-19.1
    X0, X1, Y0, Y1 = -8.05, 8.05, -19.1, 19.1
    front = ([X0, Y0], [X1, Y0]); rear = ([X1, Y1], [X0, Y1])
    east = ([X1, Y0], [X1, Y1]); west = ([X0, Y1], [X0, Y0])
    for seg in (front, rear, east, west):
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)
    g.quad("roof", P([X0, Y0], 11.15), P([X1, Y0], 11.15),
           P([X1, Y1], 11.15), P([X0, Y1], 11.15), u=5, v=10, normal=[0, 1, 0])
    f = front
    def at(x): return (x - X0) / (X1 - X0)
    # horizontal Prairie bands: belt courses at floor lines + stone name band
    for h0, h1, off, mat in [(3.95, 4.25, 0.12, "trim"), (7.35, 7.62, 0.10, "wall"),
                             (7.62, 7.95, 0.14, "trim"), (10.55, 10.8, 0.12, "wall")]:
        B.strip(f[0], f[1], h0, h1, mat, off)
    # corbelled cornice: stepped strips + pendant blocks + dentil row
    for h0, h1, off in [(10.8, 11.05, 0.20), (11.05, 11.32, 0.34), (11.32, PARAPET, 0.24)]:
        B.strip(f[0], f[1], h0, h1, "wall", off)
    B.strip(f[0], f[1], PARAPET, PARAPET + 0.12, "trim", 0.28)  # stone coping
    for i in range(28):
        B.rect(f[0], f[1], (i + 0.5) / 28, 0.26, 10.82, 11.04, mat="wall", trim=False, mullions=0)
    for x in (-6.9, -3.45, 0.0, 3.45, 6.9):  # pendant brickwork drops
        B.rect(f[0], f[1], at(x), 0.55, 10.05, 10.85, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], at(x), 0.3, 9.8, 10.05, mat="wall", trim=False, mullions=0)
    # raised parapet blocks (photo p.3: corners + centre)
    for x, w in [(-7.2, 1.7), (0.0, 2.2), (7.2, 1.7)]:
        B.box("wall", x - w / 2, x + w / 2, Y0 - 0.1, Y0 + 0.55, PARAPET, 12.25)
        B.box("trim", x - w / 2 - 0.06, x + w / 2 + 0.06, Y0 - 0.16, Y0 + 0.6, 12.25, 12.37)
        B.disc(f[0], f[1], at(x), 0.34, 11.95, "trim", 0.1, seg=8)  # cross/diamond motif approx
    # upper floors: 4 wide flat-arch windows + narrow slits between (p.3)
    for (h0, h1) in [(4.85, 7.15), (8.35, 10.45)]:
        for x in (-5.85, -1.95, 1.95, 5.85):
            B.rect(f[0], f[1], at(x), 2.0, h0, h1, mullions=2)
            B.strip([x - 1.15, Y0], [x + 1.15, Y0], h1 + 0.06, h1 + 0.24, "trim", 0.1)  # flat arch/lintel
            for k in range(5):  # corbelled brick beneath sill
                B.rect(f[0], f[1], at(x - 0.8 + k * 0.4), 0.2, h0 - 0.42, h0 - 0.16,
                       mat="wall", trim=False, mullions=0)
        for x in (-3.9, 0.0, 3.9):
            B.rect(f[0], f[1], at(x), 0.38, h0 + 0.55, h1 - 0.25, mullions=0)
    # ground: sign band, flat sheet-metal awning/canopy full width, storefronts
    B.strip(f[0], f[1], 3.35, 3.95, "trim", 0.1)
    g.box("roof", [0, 3.28, -(Y0 - 0.85)], [16.3, 0.14, 1.9])          # canopy slab
    g.box("accent", [0, 3.05, -(Y0 - 1.72)], [16.3, 0.34, 0.08])       # canopy fascia
    for cx in (-4.6, 4.6):  # two storefronts: display glass + door
        B.rect(f[0], f[1], at(cx - 0.7), 3.4, 0.45, 2.95, mullions=2)
        B.door(f[0], f[1], at(cx + 1.95), w=1.05, h0=0.1, h1=2.75, transom=True)
        B.strip([cx - 2.6, Y0], [cx + 2.6, Y0], 2.98, 3.32, "accent", 0.08)  # amethyst transom band
    B.door(f[0], f[1], at(0), w=1.8, h0=0.1, h1=2.9, double=True, transom=True)  # central hotel entry
    B.steps(f[0], f[1], at(0), w=2.4, top=0.22, n=2)
    for x in (-7.7, -1.35, 1.35, 7.7):  # cast-iron storefront pillars
        B.column(x, Y0 - 0.12, 0, 3.35, r=0.11, mat="accent", square=True)
    # party-wall sides: plain, sparse windows toward rear (inferred, labeled)
    for seg, sgn in [(east, 1), (west, -1)]:
        B.strip(seg[0], seg[1], 10.9, 11.35, "wall", 0.16)
        for t in (0.62, 0.78, 0.92):
            for (h0, h1) in [(4.9, 7.0), (8.4, 10.4)]:
                B.rect(seg[0], seg[1], t, 1.1, h0, h1, mullions=1)
    # rear: regular hotel-room windows + door
    for x in (-6, -3, 0, 3, 6):
        for (h0, h1) in [(4.9, 7.0), (8.4, 10.4)]:
            B.rect(rear[0], rear[1], (X1 - x) / (X1 - X0), 1.15, h0, h1, mullions=1)
    B.door(rear[0], rear[1], 0.5, w=1.2, h0=0.1, h1=2.8, transom=False)
    # small gable-roofed trunk-storage structure on roof (S7)
    B.box("wall", -2.6, 2.6, 10.0, 15.0, 11.15, 12.75)
    B.gable(-2.6, 2.6, 10.0, 15.0, 12.75, 13.8, axis="y", mat="roof", over=0.25, gable_mat="wall")
    B.rect([2.6, 10.0], [2.6, 15.0], 0.5, 0.9, 11.6, 12.4, mullions=0)
    B.chimney(-5.5, 14.0, 11.15, 12.9, w=0.8)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Margaret Block", GERS, B,
        [0.72, 0.58, 0.44, 1], [0.34, 0.33, 0.32, 1], [0.16, 0.20, 0.24, 1],
        PARAPET, 12.37,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. 3-story Prairie Commercial masonry, "
        "4 wide windows/floor + slits, stone name band, corbelled cornice/pendants, raised parapet "
        "blocks, storefronts + central double door, full-width canopy, gable trunk house on roof. "
        "Parapet 11.6m/total 12.37m by photo proportion; Overture has no height (5.0m default rejected, flagged). "
        "Footprint 16.1x38.2m Overture rectangle used as-is. No generator, no photo textures.",
        texture="brick")
