#!/usr/bin/env python3
"""Anderson School, Gallatin Gateway (81000354) — manual bespoke.
Evidence: inventory Text item 19 + Photo p.1 (1980, from southeast).
- "one story, detached, square, frame building with a hip roof and clapboard siding"
- "five large windows on the west wall and four smaller square windows on the south wall"
- "central entry door is flanked by one large and one small window of each side
  and covered by an open hip roofed porch" (east front in photo)
- "gable roofed dormer extends from the east and west sides of the roof"
- concrete foundation; long frame stable to west (contributing, excluded).
Footprint 13.7x10.9m; Overture h3.26m as eave, hip ridge 6.1m per photo.
Dark siding in B/W photo modelled dark brown-red, white trim."""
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
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'58e92662-6380-4c26-a3e4-d6da41c49941','version':2,
  'outline':[[-111.1045983,45.5981305],[-111.1047713,45.5981279],[-111.1047684,45.5980316],[-111.1045953,45.5980343],[-111.1045983,45.5981305]]},
]
footprints.use(FOOTPRINTS, name='Anderson School')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("81000354", wall=(0.40, 0.26, 0.20), roof=(0.36, 0.34, 0.33),
      trim=(0.94, 0.92, 0.88), accent=(0.30, 0.20, 0.15))
b.walls(0.7, mat="stone")                 # concrete foundation, raised basement lights
b.walls(3.45, h0=0.7)                     # clapboard, one story
hip_roof_bbox(b, 3.45, 6.35, ridge_frac=0.4)         # hip roof, wide eaves

def dormer(cx, cy, s):
    """Gable dormer on east (s=+1) / west (s=-1) hip slope."""
    b.box("wall", cx, cy, 3.6, 5.0, 1.5, 1.7)
    x1 = cx + s * 0.95
    b.tri("wall", [x1, 5.0, -(cy - 0.95)], [x1, 5.0, -(cy + 0.95)], [x1, 5.75, -cy])
    for yy in (cy - 0.95, cy + 0.95):
        b.quad("roof", [cx - s * 0.8, 5.0, -yy], [x1, 5.0, -yy],
               [x1, 5.75, -cy], [cx - s * 0.8, 5.75, -cy])
    b.box("trim", cx + s * 0.80, cy, 3.95, 5.0, 0.12, 0.95)
    b.box("glass", cx + s * 0.86, cy, 4.05, 4.92, 0.12, 0.75)
dormer(4.6, -0.9, +1)                     # east dormer over entry (photo)
dormer(-7.3, -0.9, -1)                    # west dormer (text)
b.porch(3, width_frac=0.52, h=3.0, depth=2.0)   # open hip-roofed entry porch, east
panels(b, 3, 5, 1.1, 2.8, w=0.72, door_at=2)  # door flanked by large+small each side
for y in (-3.55, 1.65):
    b.box("trim", 7.35, y, 0, 2.85, 0.18, 0.18)  # porch posts (photo p.1)
b.box("roof", 6.45, -0.95, 2.85, 3.12, 2.3, 6.0)  # porch hip-roof cap/fascia
for x in (-6.4, -5.5, -4.6, -3.7, -0.6):  # south: grouped band of 4 + 1 square (photo)
    b.box("trim", x, -6.52, 1.85, 2.8, 0.82, 0.14); b.box("glass", x, -6.58, 1.95, 2.7, 0.64, 0.14)
panels(b, 1, 5, 1.1, 2.8, w=0.9)    # west: five large windows (text)
panels(b, 0, 3, 1.1, 2.8, w=0.9)    # north: inferred
b.box("wall", -3.4, 0.4, 4.4, 6.9, 0.52, 0.52)  # brick chimney (photo, west of ridge)
b.box("trim", -3.4, 0.4, 6.9, 7.05, 0.68, 0.68)
finish(b, iterations=3, eave=3.45, total=7.05,
       height_source="Overture 3.26m approx as eave; hip ridge/chimney from photo",
       gaps=["Contributing frame stable west of school excluded: matched building only",
             "North elevation undocumented, fenestration inferred; bungalow-style "
             "eave brackets omitted",
             "Siding colour inferred from dark tone in B/W photo"],
       mismatch="None major: near-square footprint matches square hip-roofed type; "
                "east entry porch and south 4-window wall align with photo viewpoint.",
       quotes=["one story, detached, square, frame building with a hip roof and clapboard siding",
               "five large windows on the west wall and four smaller square windows on the south wall",
               "central entry door is flanked by one large and one small window of each side "
               "and covered by an open hip roofed porch",
               "gable roofed dormer extends from the east and west sides of the roof"],
       photo_pages=[1],
       review_notes="Independent review 2026-12-24 (render3 az35): FIXED south grouped band of 4 + 1 square window, east door flanked large+small (5 openings), dormer window, porch posts/cap, narrower chimney. Verdict fixed.")

# --- county-package candidate (2026-12-29 redo, 81000354 Anderson School): this bespoke
# script's legacy finish writes models/montana/by-gers/58e92662-6380-4c26-a3e4-d6da41c49941/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/58e92662-6380-4c26-a3e4-d6da41c49941/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
