#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01000203 Lee Creek Snowshoe Cabin -- MANUAL bespoke, Tier C batch C.
# Evidence 2026-12-28: Section 7 + photos (exterior viewing south, interior).
# Single-level log, reverse saddle notch square-cut ends, wood-strip chinking,
# log-framed gable roof corrugated metal, roofline extends to large front porch
# full width (sides partly enclosed rough lumber), 2 shuttered wood windows,
# vertical-plank door, stoop on log base, sill logs on stone piers, brown finish,
# woodstove metal chimney.
# Match: 1a09afe4 named "Patrol Cabin", only building in 1km envelope, place
# "Lee Creek Snowshoe Cabin" 80m E. NRHP point 56m SE (locator offset).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d','version':2,
  'outline':[[-113.6238797,48.9864102],[-113.623943,48.9863803],[-113.6238778,48.9863231],[-113.6238172,48.9863512],[-113.6238797,48.9864102]]},
]
footprints.use(FOOTPRINTS, name='Lee Creek Snowshoe Cabin')
from _big_horn_helpers import band, panels
REF='01000203'; GERS='1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d'
b=B(REF, wall=(0.38,0.28,0.19), roof=(0.55,0.56,0.55), trim=(0.30,0.22,0.15), accent=(0.45,0.34,0.23))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.30,0.21,0.14); b.colors['stone']=(0.52,0.50,0.47)
EAVE=2.55
b.walls(EAVE,mat='wall')
for h in (0.45,0.95,1.45,1.95): band(b,h,h+0.09,'accent',0.05)  # log courses/chinking
band(b,0,0.3,'stone',0.08)            # stone piers / sill
b.gable_roof(EAVE,4.35)               # corrugated metal gable, principal axis
# front porch: roof extension + posts along SE long edge (edge1), stoop
b.porch(1,width_frac=0.85,h=2.35,depth=1.7)
panels(b,1,3,1.05,2.05,w=0.85,door_at=1)   # shuttered windows + plank door
panels(b,3,2,1.05,2.05,w=0.8)               # rear windows
panels(b,0,1,1.15,2.0,w=0.75)
b.box('trim',b.cx+0.8,b.cy+0.5,3.6,4.9,0.22,0.22)  # woodstove metal flue
finish(b,ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf')  # JUDGE r1: porch front viewpoint
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf').read_bytes())
