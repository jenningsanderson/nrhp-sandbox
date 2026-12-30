#!/usr/bin/env python3
"""Chicago, Milwaukee & St. Paul Passenger Depot, Great Falls (88001119) — manual.
Evidence: Text S7 + Photos pp.1 (SE),3 (NW),5 (NE baggage),7 (tower/gable end).
- "two-story building approximately 45' x 250' ... brick superstructure ...
  'flash' brick"; "Mission style tile roofs ... exaggerated, square towers"
- "square tower rises 135' from the sidewalk to the topmost roof tile";
  trademark tile signs "17' by 10' ... placed 100' above the ground", 4 sides
- "tiled gabled roof, the blind arcading in the gable ends ... terra cotta
  detailing ... belt coursing, the corbelled parapet, and decorative chimney cap"
- waiting-room windows: narrow 1/1 pair flanking fixed pane, tripart transom,
  round-headed fanlight; baggage/express 1-story portion, large fixed units
- "pressed metal canopies supported by chains" over entrance doors.
Footprint diagonal NW-SE, ~61m long x ~13m wide, notch at SW tower end;
nomination length 250ft=76.2m exceeds footprint: form sculpted to footprint
extent, tower 41.1m (135ft) exact from text. Overture h7.43m ~ main eave."""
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
 {'gersId':'9aba6d45-14a3-4c3a-9722-44220da5f294','version':2,
  'outline':[[-111.3085732,47.507118],[-111.3085861,47.5071276],[-111.3083039,47.5073],[-111.3083965,47.5073692],[-111.3086787,47.5071968],[-111.3089919,47.5070054],[-111.3088864,47.5069267],[-111.3088458,47.5068963],[-111.3087951,47.5069273],[-111.3088357,47.5069577],[-111.3085732,47.507118]]},
]
footprints.use(FOOTPRINTS, name='Chicago, Milwaukee and St. Paul Passenger Depot')
from _batch2_finish import finish, panels, gable_prism, hip_roof_bbox

b = B("88001119", wall=(0.43, 0.25, 0.19), roof=(0.56, 0.33, 0.23),
      trim=(0.82, 0.70, 0.56), accent=(0.90, 0.86, 0.78))
YAW = math.atan2(0.69, 0.72)              # long axis SW->NE along footprint
U = (math.cos(YAW), math.sin(YAW)); V = (-U[1], U[0])
O = (-15.5, -15.0)                        # tower centre approx (SW notch)
def pt(s, t, h):
    return [O[0] + U[0] * s + V[0] * t, h, -(O[1] + U[1] * s + V[1] * t)]
def centre(s, t=0):
    return O[0] + U[0] * s + V[0] * t, O[1] + U[1] * s + V[1] * t
# Main two-story block s=7..39, width 13m (45ft), eave 8.6, tile gable ridge 11.9
cx, cy = centre(23); b.box("wall", cx, cy, 0, 8.6, 32, 13, yaw=YAW)
for t0, t1 in ((-6.9, 0), (0, 6.9)):
    b.quad("roof", pt(6.6, t0, 8.6), pt(39.4, t0, 8.6), pt(39.4, t1, 11.2), pt(6.6, t1, 11.2))
for s in (7.0, 39.0):                     # brick gable ends w/ blind arcading zone
    b.tri("wall", pt(s, -6.5, 8.6), pt(s, 6.5, 8.6), pt(s, 0, 11.15))
b.box("trim", cx, cy, 5.6, 5.95, 32.2, 13.2, yaw=YAW)   # terra-cotta belt course
# One-story baggage/express wing s=39..58, lower tile roof
cx, cy = centre(48.5); b.box("wall", cx, cy, 0, 5.3, 19, 12, yaw=YAW)
b.box("roof", cx, cy, 5.3, 5.55, 19.4, 12.4, yaw=YAW)   # flat baggage roof
b.box("trim", cx, cy, 4.95, 5.3, 19.3, 12.3, yaw=YAW)   # corbelled parapet/cornice
# Square tower at SW end: 38m shaft + pyramidal tile cap to 41.1m (135ft)
cx, cy = centre(2.5)
for _z in range(0, 40, 6):  # stacked shaft segments (belt-course joints)
    b.box("wall", cx, cy, _z, min(_z + 6, 40.2), 7.2, 7.2, yaw=YAW)
b.box("trim", cx, cy, 39.4, 40.2, 7.7, 7.7, yaw=YAW)    # corbelled parapet band
b.box("wall", cx, cy, 40.2, 41.1, 7.5, 7.5, yaw=YAW)    # flat parapet cap (photo p.7)
b.box("roof", cx, cy, 40.95, 41.1, 6.6, 6.6, yaw=YAW)   # inset tile roof behind parapet
for sgn, (ds, dt) in enumerate([(0, 3.72), (0, -3.72), (3.72, 0), (-3.72, 0)]):
    px, py = centre(2.5 + ds, dt)         # 17x10ft tile trademark panels at 100ft
    b.box("accent", px, py, 29.0, 32.0, 5.2 if ds == 0 else 0.25,
          0.25 if ds == 0 else 5.2, yaw=YAW)
    px, py = centre(2.5 + ds * 1.01, dt * 1.01)
    b.box("glass", px, py, 34.6, 36.4, 1.6 if ds == 0 else 0.22,
          0.22 if ds == 0 else 1.6, yaw=YAW)            # paired tower windows above sign
# Arched waiting-room openings + upper windows, manual panels on box faces
for side in (6.58, -6.58):
    for s in (10.5, 14, 17.5, 21, 24.5, 28, 31.5, 35):
        px, py = centre(s, side)
        b.box("trim", px, py, 0.7, 5.0, 2.3, 0.16, yaw=YAW)
        b.box("accent", px, py, 0.85, 4.85, 2.0, 0.22, yaw=YAW)  # blind arch panel
        b.box("glass", px, py, 1.0, 3.6, 1.1, 0.28, yaw=YAW)     # waiting-room window
        b.box("trim", px, py, 6.1, 8.05, 1.25, 0.16, yaw=YAW)
        b.box("glass", px, py, 6.2, 7.95, 1.0, 0.22, yaw=YAW)    # upper 1/1 window
    for s in (43, 48, 53):                                       # baggage fixed units
        px, py = centre(s, side * 0.92)
        b.box("trim", px, py, 1.0, 4.1, 2.4, 0.16, yaw=YAW)
        b.box("glass", px, py, 1.1, 4.0, 2.15, 0.22, yaw=YAW)
for side in (3.72, -3.72):
    for ds in (-1.8, 0, 1.8):
        px, py = centre(2.5 + ds, side)
        b.box("trim", px, py, 25.6, 27.4, 0.85, 0.18, yaw=YAW)
        b.box("glass", px, py, 25.75, 27.25, 0.6, 0.24, yaw=YAW)  # arched trio below sign
    for z in (12.0, 19.0):
        px, py = centre(2.5, side)
        b.box("glass", px, py, z, z + 1.3, 0.55, 0.2, yaw=YAW)    # shaft slit windows
# Pressed-metal entrance canopies (slabs) both elevations + tower doors
for s, t in [(16, 7.6), (16, -7.6), (2.5, 4.6), (2.5, -4.6)]:
    px, py = centre(s, t); b.box("accent", px, py, 3.5, 3.75, 4.6, 2.2, yaw=YAW)
cx, cy = centre(37.5, 2.5); b.box("wall", cx, cy, 9.0, 12.4, 1.0, 1.0, yaw=YAW)  # chimney
b.box("trim", cx, cy, 12.4, 12.7, 1.35, 1.35, yaw=YAW)  # decorative cap
finish(b, iterations=4, eave=8.6, total=41.1,
       height_source="nomination tower 135ft=41.1m, sign at 100ft; Overture 7.43m "
                     "approx main eave, raised to 8.6m for 2-story waiting room",
       gaps=["Trademark tile lettering rendered as plain tile panels (17x10ft at 100ft)",
             "Blind arcading, corbelled parapet detail and fanlight mullions simplified",
             "Platform/trackside canopy run and interior waiting-room volume not modelled",
             "Skylights (ca.1972, west roof slope) omitted as non-historic"],
       mismatch="Footprint ~61m long vs nomination 250ft (76.2m) x 45ft: polygon is "
                "short/truncated at baggage end. Form, width and tower rooted to "
                "footprint extent; length discrepancy flagged, not stretched.",
       quotes=["two-story building approximately 45' x 250' in dimension",
               "square tower rises 135' from the sidewalk to the topmost roof tile",
               "trademark designs measure 17' by 10' and are placed 100' above the ground",
               "Mission style tile roofs, and possess exaggerated, square towers"],
       photo_pages=[1, 3, 5, 7],
       review_notes="Independent review 2026-12-24 (render3 az0): FIXED tower pyramid cap -> flat parapet (photo p.7), baggage gable -> flat roof, blind-arch panels, arched trio/slits below sign. Tower 135ft=41.1m, sign 17x10ft centred 100ft verified. footprintMismatch ~61m vs 76.2m honest. Verdict fixed/held on length.")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(_REPO / 'models/montana/by-gers/9aba6d45-14a3-4c3a-9722-44220da5f294/model.gltf',
                 _Path(__file__).resolve().parent / 'candidate.gltf')
