#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80002400 Belt Jail, Castner St Belt -- MANUAL bespoke, Tier C batch C.
# Evidence 2026-12-28: nomination text + photo front (west) facade. One-story
# native stone, 28'4"x30'4" (8.6x9.2m), buff sandstone random ashlar, larger
# stones front, walls >1ft, dressed sills/lintels, solid 2x8 slightly pitched
# shed roof built-up covering, front 2 tall barred windows flanking single
# central door, no side openings, rear 3 horizontal barred windows high near roof.
# Match reassigned f7588331 (39m, 87.5m2, 12.5x12.9 bbox rotated square):
# size/shape fits 80m2 jail; nearest cb2f05c5 rejected (210m2, 21x20m, contains
# 33 Castner -- oversize/other building), 909f873b rejected (113m2 S, 23 Castner).
# Assumptive: no jail name/address point on f7588331 (37 Castner adjacent).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f7588331-79f6-44a5-9206-ce11a93c94d4','version':2,
  'outline':[[-110.928592,47.386037],[-110.928695,47.385999],[-110.928632,47.385921],[-110.928529,47.385959],[-110.928592,47.386037]]},
]
footprints.use(FOOTPRINTS, name='Belt Jail')
from _big_horn_helpers import band, panels
REF='80002400'; GERS='f7588331-79f6-44a5-9206-ce11a93c94d4'
b=B(REF, wall=(0.72,0.63,0.49), roof=(0.40,0.37,0.33), trim=(0.62,0.54,0.42), accent=(0.66,0.57,0.44))
b.colors['glass']=(0.16,0.18,0.20); b.colors['door']=(0.38,0.32,0.26); b.colors['stone']=(0.68,0.59,0.46)
EAVE=3.65
b.walls(EAVE,mat='wall')
for h in (0.9,1.8,2.7): band(b,h,h+0.10,'accent',0.04)  # ashlar coursing
b.flat_roof(EAVE)                     # slightly pitched shed roof approx flat+parapet
# west front (edge0 SW-facing): central door + 2 tall barred windows
panels(b,0,3,0.75,2.95,w=0.95,door_at=1)
# rear (edge2): 3 high horizontal cell windows; sides blank per text
panels(b,2,3,2.55,3.25,w=1.15)
finish(b,ROOT/f'models/montana/cascade/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/cascade/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
