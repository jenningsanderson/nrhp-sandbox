#!/usr/bin/env python3
"""Northern Pacific Railroad Settling Tanks, Glendive (87002507) — manual bespoke.
Evidence: inventory Physical Description + Photos pp.1 (looking east),3 (SW tank),
5 (caretaker residence, excluded).
- "irregular shaped maintenance and repair building consisting of semi-circular
  and circular shaped conical roof section, joined by a centered two story
  gable roof post and beam building with a front shed roof section"
- "Center section has cedar shingle roof ... asphalt sheet siding on the sides
  and vertical bond siding on gable ends"; south shed section vertical board
- tanks "have concrete foundation, vertical board top (upper side has a gabled
  roof dormer/with partial gable return and molded eaves and conical asphalt
  sheet roof)"
- photo p.3: curved tank wall, concrete lower / board upper, big overhead door.
Footprint is a 15.0x26.6m ML blob around the complex; evidence form (two round
conical-roof tanks + centre gable block + shed) sculpted to its extent/centroid.
No Overture height. Caretaker residence NE excluded: matched complex only."""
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
 {'gersId':'a4fe4fc0-2678-47f9-9ab1-54b688682d27','version':1,
  'outline':[[-104.7177503,47.1069478],[-104.7179327,47.1069386],[-104.7179139,47.1067616],[-104.717922,47.1067086],[-104.7177503,47.1067068],[-104.7177342,47.106778],[-104.7177503,47.1069478]]},
]
footprints.use(FOOTPRINTS, name='Northern Pacific Railroad Settling Tanks')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("87002507", wall=(0.79, 0.74, 0.65), roof=(0.34, 0.32, 0.30),
      trim=(0.88, 0.84, 0.76), accent=(0.45, 0.42, 0.38))
CX = -0.6

def tank(cx, cy, r, h_wall, h_apex, arc=(0.0, 2 * math.pi)):
    seg = 22
    for i in range(seg):
        a1 = arc[0] + (arc[1] - arc[0]) * i / seg
        a2 = arc[0] + (arc[1] - arc[0]) * (i + 1) / seg
        p = lambda rr, a, h: [cx + rr * math.cos(a), h, -(cy + rr * math.sin(a))]
        b.quad("stone", p(r, a1, 0), p(r, a2, 0), p(r, a2, 1.83), p(r, a1, 1.83))    # 6ft concrete
        b.quad("wall", p(r, a1, 1.83), p(r, a2, 1.83), p(r, a2, h_wall), p(r, a1, h_wall))  # 4ft frame
        b.tri("roof", p(r + 0.35, a1, h_wall), p(r + 0.35, a2, h_wall), [cx, h_apex, -cy])  # cone
tank(CX, -8.2, 5.3, 3.05, 5.6)            # south circular tank, 10ft walls (text)
tank(CX, 3.9, 5.0, 3.05, 5.35, arc=(0.0, math.pi))  # north semicircular tank
b.box("wall", CX, 3.9, 0, 3.05, 10.0, 0.25)         # flat diameter wall vs centre
# Centre two-story gable post-and-beam block, ridge E-W (gable ends E/W, photo p.1)
b.box("wall", CX, 0.1, 0, 5.3, 7.6, 7.4)
sec = [(-3.9, 5.3), (0.1, 7.9), (4.1, 5.3)]   # (y,z) gable section, extruded in x
for (ya, za), (yb, zb) in zip(sec, sec[1:]):
    b.quad("roof", [CX - 4.1, za, -ya], [CX + 4.1, za, -ya],
           [CX + 4.1, zb, -yb], [CX - 4.1, zb, -yb])
for x in (CX - 3.82, CX + 3.82):          # vertical-board gable ends
    b.tri("accent", [x, 5.3, 3.7], [x, 5.3, -3.9], [x, 7.85, -0.1])
# Front (west) shed-roof section
b.box("wall", CX - 5.6, 0.1, 0, 3.1, 3.6, 7.0)
b.box("roof", CX - 5.6, 0.1, 3.1, 3.45, 4.0, 7.4)
# Openings: overhead doors in tank + centre, small square windows (photos)
b.box("accent", CX - 5.15, -8.2, 0.05, 2.9, 0.35, 3.1)   # tank overhead door, west
b.box("accent", CX - 3.9, -1.6, 0.05, 2.9, 0.35, 2.6)    # centre shop door
for (x, y, z) in [(CX - 7.45, 1.8, 1.6), (CX - 7.45, -1.6, 1.6),
                  (CX - 3.9, 2.2, 3.9), (CX + 3.9, 0.1, 3.9), (CX, -13.35, 2.2)]:
    b.box("glass", x, y, z, z + 0.85, 0.18, 0.85)
b.box("wall", CX + 2.6, -10.6, 3.8, 4.65, 1.1, 1.1)       # gabled dormer on tank cone
b.box("roof", CX + 2.6, -10.6, 4.65, 4.92, 1.35, 1.35)
# East face of centre block: shop door + windows (photo p.1 looking east)
b.box("accent", CX + 3.88, -1.8, 0.05, 2.9, 0.2, 2.4)
for yy in (1.6, 3.0):
    b.box("glass", CX + 3.88, yy, 3.6, 4.6, 0.2, 0.9)
finish(b, iterations=3, eave=5.3, total=7.9,
       height_source="tank walls 10ft=3.05m to eaves (6ft concrete+4ft frame, text); "
                     "2-story centre/cone apexes from photos (no Overture height)",
       gaps=["Caretaker/pumper residence NE (Photo p.5) excluded: matched complex only",
             "Tank diameters/positions estimated (no plan dimensions in text); wall "
             "height 10ft and semicircular north tank are from text",
             "Asphalt-sheet vs vertical-board siding distinction simplified; "
             "post-and-beam structure not shown"],
       mismatch="MAJOR: Overture polygon is a 15.0x26.7m irregular blob, not the "
                "circular/semicircular tanks; it extends ~4.5m north beyond the "
                "semicircular tank (yard/residence merged). Evidence form sculpted "
                "to centroid/south extent; do not trust polygon edges.",
       quotes=["semi-circular and circular shaped conical roof section, joined by a "
               "centered two story gable roof post and beam building",
               "Center section has cedar shingle roof",
               "concrete foundation, vertical board top",
               "conical asphalt sheet roof"],
       photo_pages=[1, 3],
       review_notes="Independent review 2026-12-24 (render3 az35): FIXED tank walls 3.7m -> 10ft/3.05m (6ft concrete+4ft frame), north tank full circle -> semicircular, lower cones. footprintMismatch MAJOR verified honest. Verdict fixed/held on plan dimensions.")

# --- county-package candidate (2026-12-29 redo, 87002507 Northern Pacific Railroad Settling Tanks): this bespoke
# script's legacy finish writes models/montana/by-gers/a4fe4fc0-2678-47f9-9ab1-54b688682d27/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/a4fe4fc0-2678-47f9-9ab1-54b688682d27/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
