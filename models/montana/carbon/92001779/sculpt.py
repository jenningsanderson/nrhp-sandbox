#!/usr/bin/env python3
"""Fromberg Opera House (92001779) — manual bespoke.
Evidence: Text S7 + Photos pp.1 (1988 SE),3 (1992 N/W).
- "one-story building is rectangular in plan ... asphalt-shingled gable roof"
- "exterior walls were refinished with stucco in 1940" over clapboard;
  "elaborate pattern of rectangular, scalloped, and diamond wood shingles
  accent the south gable; they frame the top of a round opening"
- north gable clapboard with "round window with a quatrefoil wood-sash"
- "wide eave overhangs ... decorative cut rafter and purlin tails"
- "narrow, two-over-two, double-hung wood-sash" windows; pair of slab doors
  east wall toward south; paneled doors east-north and west-north.
Footprint 13.5x27.6m stepped west side; Overture h4.63m taken as eave,
ridge 8.4m from tall-hall photos. South gable is the show front."""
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
 {'gersId':'5a8b41df-3ec6-452b-b9c7-ddb12061d276','version':4,
  'outline':[[-108.9074323,45.3930408],[-108.9074302,45.392956],[-108.9072667,45.392958],[-108.9072728,45.3932059],[-108.9074391,45.3932039],[-108.907435,45.3930407],[-108.9074323,45.3930408]]},
]
footprints.use(FOOTPRINTS, name='Fromberg Opera House')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("92001779", wall=(0.90, 0.87, 0.80), roof=(0.40, 0.42, 0.43),
      trim=(0.94, 0.92, 0.86), accent=(0.30, 0.24, 0.18))
b.walls(0.6, mat="stone")
b.walls(4.63, h0=0.6)                     # stucco walls, tall one story
gable_prism(b, 4.63, 8.4, axis='y', over=0.65)  # wide eave overhangs      # ridge N-S
# Dark patterned-shingle south gable overlay + round Legion-emblem opening
b.tri("accent", [-3.4, 4.63, 11.95], [9.4, 4.63, 11.95], [3.0, 8.35, 11.95])
b.tri("accent", [-4.1, 4.63, -15.65], [8.9, 4.63, -15.65], [2.4, 8.35, -15.65])  # north gable
def disc(cx, cy, cz, r, mat, plane="south"):
    cen = [cx, cz, -cy]
    for i in range(16):
        a1, a2 = 2 * math.pi * i / 16, 2 * math.pi * (i + 1) / 16
        p1 = [cx + r * math.cos(a1), cz + r * math.sin(a1), -cy]
        p2 = [cx + r * math.cos(a2), cz + r * math.sin(a2), -cy]
        b.tri(mat, cen, p1, p2)
disc(3.0, -12.02, 6.1, 1.05, "trim"); disc(3.0, -12.14, 6.1, 0.88, "accent"); disc(3.0, -12.26, 6.1, 0.4, "trim")  # dark emblem disc
disc(2.4, 15.72, 6.1, 0.7, "trim");  disc(2.4, 15.78, 6.1, 0.55, "glass")
# Narrow tall windows; south front pair, long sides rhythm from photos
panels(b, 1, 2, 0.95, 3.6, w=0.8)  # tall south windows
panels(b, 2, 3, 1.2, 3.4, w=0.85)   # east: 3 windows + slab doors (photo p.1)
panels(b, 4, 4, 1.2, 3.4, w=0.85)   # west (north stretch)
panels(b, 0, 2, 1.2, 3.4, w=0.85)   # west (south stretch)
panels(b, 3, 2, 1.2, 3.4, w=0.85, door_at=0)  # north, boarded door
b.box("door", 9.22, -8.5, 0.05, 2.6, 0.18, 1.9)      # east slab double doors (south end)
b.box("door", 9.2, 11.5, 0.05, 2.4, 0.3, 1.0)       # east paneled door (north end)
b.box("stone", 10.3, -8.5, 0, 0.35, 2.0, 3.2)       # concrete stoop in photo p.1
b.box("accent", 2.7, 6.0, 8.0, 8.9, 0.35, 0.35)     # roof vent pipe (photo p.3)
finish(b, iterations=4, eave=4.63, total=8.9,
       height_source="Overture height 4.63m as eave; ridge from tall-hall photo proportions",
       gaps=["Shingle pattern in gables rendered as dark shingle field, individual "
             "scallop/diamond pattern and Legion emblem not modelled",
             "Cut rafter/purlin tails, beaded soffits and eyelet window trim omitted",
             "Stucco-over-clapboard patches not shown; original south entry (stuccoed over) omitted"],
       mismatch="Stepped west footprint edge retained as-is; plan otherwise matches "
                "rectangular hall with south show gable in photos.",
       quotes=["one-story building is rectangular in plan, rests on a newer concrete "
               "foundation, and is topped by an asphalt-shingled gable roof",
               "exterior walls were refinished with stucco in 1940",
               "elaborate pattern of rectangular, scalloped, and diamond wood shingles "
               "accent the south gable",
               "narrow, two-over-two, double-hung wood-sash"],
       photo_pages=[1, 3],
       review_notes="Independent review 2026-12-24 (render3 az0): FIXED east windows 5->3, wide eave overhang, dark emblem disc, taller south windows. Verdict fixed (minor).")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(_REPO / 'models/montana/by-gers/5a8b41df-3ec6-452b-b9c7-ddb12061d276/model.gltf',
                 _Path(__file__).resolve().parent / 'candidate.gltf')
