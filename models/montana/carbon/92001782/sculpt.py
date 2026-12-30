#!/usr/bin/env python3
"""Tracy McCall House, Fromberg (92001782) — manual bespoke.
Evidence: Text S7 + Photos pp.1 (S/W),3 (E/S front),5 (N/W rear); garage pp.7,9 excluded.
- "1 1/2 stories high, has brick walls ... flared side-gambrel roof with a
  prominent intersecting gambrel on the front. The gambrel ends are sided
  with wood shingles"
- "Two brick chimneys are located on the primary roof ridge, one near either end wall"
- entry centered east, "concrete arched lintel with a diamond-in-relief";
  "cottage window is located on both sides of the main entry"
- rear (west) enclosed porch + two small shed additions; front porch/balcony
  removed, balcony door remains in east gambrel (photo p.3: 3 gambrel windows).
Footprint 13.2x7.8m, east front; Overture h2.77m rejected (below 1.5-story
eave). Main gambrel over east block, low west rear wing. Contributing garage
is a separate building: matched house only."""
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
 {'gersId':'87e8aba7-ce5c-486a-9571-2fa5442d9c95','version':4,
  'outline':[[-108.9097445,45.3930792],[-108.9096801,45.393078],[-108.9096807,45.393064],[-108.9095789,45.393062],[-108.9095761,45.3931297],[-108.9097423,45.393133],[-108.9097445,45.3930792]]},
]
footprints.use(FOOTPRINTS, name='McCall, Tracy, House')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("92001782", wall=(0.52, 0.31, 0.23), roof=(0.46, 0.40, 0.34),
      trim=(0.92, 0.90, 0.84), accent=(0.60, 0.52, 0.42))
b.walls(3.3)                              # brick first story, whole footprint
b.box("trim", 3.9, 0.9, 3.18, 3.48, 8.5, 8.1)  # wide frieze band (photos pp.1,3)
# Main side-gambrel: ridge N-S, gambrel ends N/S (photo p.1 south end),
# flared lower slopes E/W. Profile in x/z extruded in y over main block.
sec = [(-0.55, 3.3), (1.1, 5.7), (2.8, 7.5), (5.0, 7.5), (6.7, 5.7), (8.35, 3.3)]
y0, y1 = -3.15, 4.95
for (xa, za), (xb, zb) in zip(sec, sec[1:]):
    b.quad("roof", [xa, za, -y0], [xb, zb, -y0], [xb, zb, -y1], [xa, za, -y1])
for y in (y0 + 0.15, y1 - 0.15):          # shingled gambrel ends N/S (fan)
    cen = [3.9, 4.6, -y]
    for (xa, za), (xb, zb) in zip(sec, sec[1:]):
        b.tri("accent", cen, [xa, za, -y], [xb, zb, -y])
    b.tri("accent", cen, [8.35, 3.3, -y], [-0.55, 3.3, -y])
for x in (2.2, 5.6):                     # south gambrel-end windows (photo p.1)
    b.box("trim", x, -3.08, 4.5, 6.1, 0.85, 0.14); b.box("glass", x, -3.14, 4.6, 6.0, 0.65, 0.14)
# Intersecting front gambrel facing east (photo p.3): profile in y/z,
# extruded in x through the main east slope, shingled east end.
fsec = [(-1.95, 3.45), (-0.95, 5.9), (0.15, 7.3), (1.65, 7.3), (2.75, 5.9), (3.75, 3.45)]
fx0, fx1 = 4.2, 8.3
for (ya, za), (yb, zb) in zip(fsec, fsec[1:]):
    b.quad("roof", [fx0, za, -ya], [fx1, za, -ya], [fx1, zb, -yb], [fx0, zb, -yb])
cen = [fx1, 4.7, -0.9]
for (ya, za), (yb, zb) in zip(fsec, fsec[1:]):
    b.tri("accent", cen, [fx1, za, -ya], [fx1, zb, -yb])
b.tri("accent", cen, [fx1, 3.45, 1.95], [fx1, 3.45, -3.75])
# East gambrel end is the show front (photo p.3): balcony door + 2 windows
for yy in (-0.15, 0.8, 1.75):
    b.box("trim", 8.34, yy, 3.82, 5.68, 0.14, 0.84)
    b.box("glass", 8.42, yy, 3.9, 5.5, 0.14, 0.62)
# Low west rear wing: enclosed porch + shed additions under shed roof
b.box("accent", -2.8, 1.85, 3.3, 3.55, 4.9, 6.1)
b.box("roof", -2.8, 1.85, 3.55, 3.8, 5.3, 6.5)
# Openings: east entry + cottage windows; arched-lintel rhythm N/S
panels(b, 3, 3, 0.9, 2.6, w=0.95, arch=True, door_at=1)
panels(b, 4, 4, 0.9, 2.6, w=0.95, arch=True)   # north
panels(b, 2, 3, 0.9, 2.6, w=0.95, arch=True)   # south main block
panels(b, 5, 2, 0.9, 2.4, w=0.9)               # west rear
b.box("stone", 8.35, 0.8, 0, 0.3, 1.1, 2.2)          # porch deck remnant
for y in (-2.2, 4.0):                                # chimneys on primary N-S ridge
    b.box("wall", 3.9, y, 7.2, 8.45, 0.6, 0.6)
    b.box("trim", 3.9, y, 8.45, 8.62, 0.78, 0.78)
finish(b, iterations=4, eave=3.3, total=8.62,
       height_source="nomination 1.5 stories + gambrel photos; Overture 2.77m rejected",
       gaps=["Contributing garage (Photos pp.7,9) excluded: matched house only",
             "Removed front porch/balcony not restored; deck remnant + balcony door shown",
             "Diamond-in-relief concrete lintels simplified to arched trim; "
             "partial eave returns omitted",
             "Rear enclosed porch/shed additions merged into one low west wing"],
       mismatch="Footprint plan fits house incl. west rear wing step; Overture "
                "height 2.77m inconsistent with 1.5-story gambrel, overridden.",
       quotes=["flared side-gambrel roof with a prominent intersecting gambrel on the front",
               "The gambrel ends are sided with wood shingles",
               "Two brick chimneys are located on the primary roof ridge, one near either end wall",
               "main entry to the house is centered on the east wall"],
       photo_pages=[1, 3, 5],
       review_notes="Independent review 2026-12-24 (render3 az70): FIXED main side-gambrel ridge E-W -> N-S with shingled N/S ends + intersecting east front gambrel; chimneys on primary ridge; frieze band. Verdict fixed.")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(_REPO / 'models/montana/by-gers/87e8aba7-ce5c-486a-9571-2fa5442d9c95/model.gltf',
                 _Path(__file__).resolve().parent / 'candidate.gltf')
