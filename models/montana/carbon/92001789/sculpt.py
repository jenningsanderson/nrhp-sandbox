#!/usr/bin/env python3
"""John Blewett House, Fromberg (92001789) — manual bespoke.
Evidence: Text S7 + Photos pp.1 (1912 NW),3 (1988 north),5 (1988 west).
- "two-story house is a brick rectangular block supported on a 3-foot tall
  foundation of coursed sandstone"; faces north to E. River St
- "irregular, combination gabled and hipped roof has a wide gable on the north
  and gables offset to one side on the east, west, and south sides"
- "brick walls rise into the gables"; "wide eave overhangs, exposed rafter tails"
- "front porch wraps around the east wall ... brick rail with sandstone cap,
  square Tuscan columns ... built-up hip roof"
- "large sandstone lintels and sandstone lug sills"; 1/1 double-hung windows;
  small fixed tracery window in north gable.
Footprint 11.6x13.3m; Overture h4.11m is below a 2-story eave, rejected:
eave 6.3m / ridge 9.2m from stories+photos. Modern garage excluded."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'29c8237a-17d4-4a8f-8452-33eb5528b4ae','version':4,
  'outline':[[-108.9021949,45.3915414],[-108.9023407,45.3915427],[-108.9023428,45.391424],[-108.902197,45.3914227],[-108.9021949,45.3915414]]},
]
footprints.use(FOOTPRINTS, name='Blewett, John, House')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("92001789", wall=(0.46, 0.27, 0.20), roof=(0.30, 0.28, 0.27),
      trim=(0.80, 0.72, 0.56), accent=(0.35, 0.22, 0.16))
b.walls(0.95, mat="stone")                # 3-ft coursed sandstone foundation
b.walls(6.3, h0=0.95)                     # two-story brick block
hip_roof_bbox(b, 6.3, 9.2, ridge_frac=0.42)  # combination gable/hip, planar slopes

def cross_gable(cx, cy, w, depth, eave, ridge, along_x=True):
    """Offset side gable: brick end triangle + two roof slopes."""
    if along_x:  # gable end faces +/-x, ridge runs in x
        s = 1 if cx > b.cx else -1
        x0, x1 = cx - depth / 2, cx + depth / 2
        b.tri("wall", [x1, eave, -(cy - w / 2)], [x1, eave, -(cy + w / 2)], [x1, ridge, -cy])
        for yy in (cy - w / 2, cy + w / 2):
            b.quad("roof", [x0, eave, -yy], [x1, eave, -yy], [x1, ridge, -cy], [x0, ridge, -cy])
    else:
        y0, y1 = cy - depth / 2, cy + depth / 2
        b.tri("wall", [cx - w / 2, eave, -y1], [cx + w / 2, eave, -y1], [cx, ridge, -y1])
        for xx in (cx - w / 2, cx + w / 2):
            b.quad("roof", [xx, eave, -y0], [xx, eave, -y1], [cx, ridge, -y1], [cx, ridge, -y0])

cross_gable(3.6, -3.4, 4.2, 2.6, 6.3, 8.1)          # east gable, offset south (inset to wall)
cross_gable(-5.8, 1.8, 4.2, 2.6, 6.3, 8.1)          # west gable, offset north (photo p.5)
# Wide north brick gable (photo p.3 show front): triangle + slopes to hip ridge
b.tri("wall", [-5.6, 6.3, -5.38], [3.4, 6.3, -5.38], [-1.1, 8.85, -5.38])
for x in (-5.6, 3.4):
    b.quad("roof", [x, 6.3, -5.75], [x, 6.3, -1.5], [-1.1, 9.15, -1.5], [-1.1, 8.85, -5.75])
# Wrap porch: north slab + east return, brick rail, Tuscan columns, hip cap
b.box("stone", -1.1, 6.6, 0, 0.55, 11.6, 2.6)
b.box("stone", 5.9, 2.2, 0, 0.55, 2.6, 6.4)
b.box("wall", -1.1, 7.75, 0.55, 1.35, 11.6, 0.3)    # brick rail, north
b.box("wall", 7.05, 2.2, 0.55, 1.35, 0.3, 6.4)      # brick rail, east
for x in (-6.4, -3.8, -1.1, 1.6, 4.3):
    b.box("trim", x, 7.75, 1.35, 3.15, 0.34, 0.34)  # Tuscan columns
for y in (4.6, 1.8, -0.6):
    b.box("trim", 7.05, y, 1.35, 3.15, 0.34, 0.34)
b.box("roof", -1.1, 6.6, 3.15, 3.38, 12.2, 3.1)     # built-up hip porch roof (slab approx)
b.box("roof", 5.9, 2.2, 3.15, 3.38, 3.1, 6.8)
b.box("glass", -1.7, 7.62, 1.4, 2.95, 8.6, 0.12)    # 1950s porch infill glazing, north
b.box("glass", 6.92, 2.2, 1.4, 2.95, 0.12, 5.6)     # infill glazing, east return
b.box("stone", -1.1, 8.35, 0, 0.35, 1.8, 1.2)       # entry steps, centre (photo p.3)
# Openings: sandstone-trimmed 1/1 windows; north door behind porch
panels(b, 0, 3, 1.3, 2.9, w=1.0, door_at=1)  # entry centred on steps (photo p.3)
panels(b, 0, 2, 4.1, 5.7, w=1.0)  # 2 upper north windows (photo p.3)
panels(b, 1, 3, 1.3, 2.9, w=1.0); panels(b, 1, 3, 4.1, 5.7, w=1.0)
panels(b, 3, 3, 1.3, 2.9, w=1.0); panels(b, 3, 3, 4.1, 5.7, w=1.0)
panels(b, 2, 3, 1.3, 2.9, w=1.0); panels(b, 2, 3, 4.1, 5.7, w=1.0)
b.box("trim", -1.1, 5.45, 6.85, 7.75, 0.95, 0.14); b.box("glass", -1.1, 5.52, 6.95, 7.65, 0.75, 0.14)  # tracery window in north gable
b.box("wall", -0.6, -5.2, 7.6, 9.6, 0.8, 0.8)  # ridge chimney, south
finish(b, iterations=4, eave=6.3, total=9.6,
       height_source="nomination 2 stories + photos; Overture 4.11m rejected as below eave",
       gaps=["Combination gable/hip roof approximated: main hip + E/W cross-gables; "
             "south offset gable and exposed rafter/purlin tails not modelled",
             "1950s porch infill glazing shown as plain glass band (mullions omitted); "
             "removed balcony not restored (1988 state modelled)",
             "SE enclosed inset porch not separately massed; brick colour from B/W photos"],
       mismatch="Footprint plan fits house; Overture height 4.11m inconsistent with "
                "2-story brick block in photos, overridden (see heightSource).",
       quotes=["two-story house is a brick rectangular block supported on a 3-foot tall "
               "foundation of coursed sandstone",
               "combination gabled and hipped roof has a wide gable on the north and "
               "gables offset to one side on the east, west, and south sides",
               "front porch wraps around the east wall and rests on a sandstone foundation",
               "large sandstone lintels and sandstone lug sills"],
       photo_pages=[1, 3, 5],
       review_notes="Independent review 2026-12-24 (render3 az150): FIXED missing wide north brick gable + tracery window (was on roof slope), cross-gables inset to walls, porch infill glazing, 2 upper north windows, entry centred on steps. Verdict fixed.")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(_REPO / 'models/montana/by-gers/29c8237a-17d4-4a8f-8452-33eb5528b4ae/model.gltf',
                 _Path(__file__).resolve().parent / 'candidate.gltf')
