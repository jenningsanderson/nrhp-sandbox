#!/usr/bin/env python3
"""Baldwin Building, Fromberg (92001777) — manual bespoke.
Evidence read/viewed: Text S7 + Photos pp.1,3,5 (1918 parade, 1988 SE views).
- "one-story building is a long rectangular block"; "mostly sheathed with drop siding"
- "newer gable roof"; "false front is straight across the south wall ... canted
  over the cutaway where it is supported on wood posts"
- "southeast corner ... cut away, a new store front installed"; store front
  "full-light wood-frame door flanked by large display windows with transoms"
- "south elevation has a pair of paneled in-swinging doors" (former buggy front)
- "east wall ... several window openings towards the south end ... north end ...
  vertical board sliding door, flanked by bands of small, multi-light windows"
- "north wall has an overhead garage door"; lattice balustrade at false-front ends.
Footprint 8.1x32.8m N-S long block matches photos (narrow south false front,
long east wall on Harley Ave). No Overture height: 1-story eave 3.8m, false
front 6.0m from photo proportions (labelled estimate)."""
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
 {'gersId':'5045403b-a070-4b22-9dd2-6f6a12f4c1dc','version':4,
  'outline':[[-108.9080242,45.391883],[-108.9079277,45.3918818],[-108.9079201,45.3921774],[-108.9080167,45.3921786],[-108.9080242,45.391883]]},
]
footprints.use(FOOTPRINTS, name='Baldwin Building')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("92001777", wall=(0.92, 0.90, 0.84), roof=(0.42, 0.38, 0.34),
      trim=(0.96, 0.94, 0.90), accent=(0.25, 0.25, 0.24))
b.walls(0.5, mat="stone")                 # concrete foundation
b.walls(3.8, h0=0.5)                      # drop siding, one story
gable_prism(b, 3.8, 5.3, axis='y')       # ridge N-S, gable ends N/S
# South false front: tall panel across e0, lattice piers at its top ends
b.box("wall", 0.5, -13.35, 3.4, 6.0, 8.3, 0.35)
for x in (-3.4, 4.4):
    b.box("trim", x, -13.35, 6.0, 6.45, 1.1, 0.4)   # lattice balustrade blocks
b.box("trim", 0.5, -13.4, 5.55, 5.8, 8.3, 0.42)     # clapboard rail / sign band
# Canted cutaway storefront at SE corner: canopy on posts + recessed glazing
b.box("roof", 0.5, -14.15, 3.35, 3.55, 8.0, 2.3)  # flat false-front soffit/canopy
for x in (-3.1, 0.5, 4.1):
    b.box("trim", x, -15.1, 0, 3.35, 0.18, 0.18)   # posts at canopy edge (photo p.3)
for mat, x, w, h1 in [("door", -2.55, 1.55, 2.7), ("glass", -0.35, 2.1, 2.9),
                      ("door", 1.45, 0.9, 2.7), ("glass", 3.25, 1.75, 2.9)]:
    b.box("trim", x, -13.18, 0.35, h1 + 0.1, w + 0.18, 0.14)
    b.box(mat, x, -13.24, 0.45 if mat == "glass" else 0.05, h1, w, 0.14)
# East wall (Harley Ave): windows south end, sliding door + multi-light bands north
for y in (-8.0, -3.0, 2.0):
    b.box("trim", 4.72, y, 1.35, 2.85, 0.14, 1.05); b.box("glass", 4.78, y, 1.45, 2.75, 0.14, 0.85)
for y in (10.5, 12.0, 18.3):  # small multi-light band flanking sliding door
    b.box("trim", 4.82, y, 1.95, 2.75, 0.14, 1.1); b.box("glass", 4.88, y, 2.05, 2.65, 0.14, 0.9)
b.box("accent", 4.75, 15.5, 0.1, 3.1, 0.25, 3.2)    # vertical-board sliding door
panels(b, 3, 4, 1.4, 2.7, w=0.9)              # west wall, inferred rhythm
panels(b, 2, 1, 0.1, 3.0, w=3.0, mat="accent")  # north overhead garage door
finish(b, iterations=3, eave=3.8, total=6.45,
       height_source="nomination 1-story + photo proportions (no Overture height)",
       gaps=["False-front/cutaway cant simplified to porch canopy on posts; "
             "Greek-fret metal sash strips and molded panels not modelled",
             "West/north fenestration partly inferred; early west addition under "
             "roof extension not separately massed",
             "Colour from B/W photos: white-painted siding as photographed 1988"],
       mismatch="None major: 8.1x32.8m N-S footprint matches long block, narrow "
                "south false front and long east Harley Ave wall in photos.",
       quotes=["one-story building is a long rectangular block, filling nearly two lots",
               "false front is straight across the south wall of the building and "
               "canted over the cutaway where it is supported on wood posts",
               "full-light wood-frame door flanked by large display windows with transoms",
               "east wall of the building, along Harley Street, has several window openings"],
       photo_pages=[1, 3, 5],
       review_notes="Independent review 2026-12-24 (render3 az0): FIXED full-width flat canopy/posts, south double doors+displays, east windows 6 tall -> 3 + north multi-light band. Verdict fixed.")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(_REPO / 'models/montana/by-gers/5045403b-a070-4b22-9dd2-6f6a12f4c1dc/model.gltf',
                 _Path(__file__).resolve().parent / 'candidate.gltf')
