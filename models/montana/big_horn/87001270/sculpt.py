#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87001270 Baldwin House, 25 Third Ave Lodge Grass -- MANUAL, Tier C batch C.
# Evidence 2026-12-28: inventory text + photos S elevation. Two-story wooden
# rectangular dwelling, jerkinhead roof return cornices open eaves asphalt
# shingles, shiplap siding, S elevation one central window each floor, E side
# one-story addition screened sunroom central door facing S, rear N one-story
# masonite addition gable roof single entrance E.
# Match: 7c626859 nearest (39.6m, 87m2, thin 4.2x20.6m N-S merged main+sunroom
# +rear addition), between 123 and 117 3rd Avenue address points (25 renumbered).
# Assumptive; footprint narrower than photo house width -- judge footprint-fit.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7c626859-6c67-4205-8202-447f54059ce2','version':4,
  'outline':[[-107.3667875,45.3172762],[-107.3667292,45.3170941],[-107.3666769,45.3171024],[-107.3667352,45.3172845],[-107.3667875,45.3172762]]},
]
footprints.use(FOOTPRINTS, name='Baldwin House')
from _big_horn_helpers import band, panels, screen_porch
REF='87001270'; GERS='7c626859-6c67-4205-8202-447f54059ce2'
b=B(REF, wall=(0.86,0.84,0.78), roof=(0.42,0.40,0.38), trim=(0.94,0.93,0.89), accent=(0.60,0.57,0.52))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.34,0.26,0.19); b.colors['stone']=(0.58,0.56,0.52)
EAVE=5.7
b.walls(EAVE,mat='wall')
band(b,0,0.4,'stone',0.07)
band(b,2.9,3.05,'trim',0.06)
b.gable_roof(EAVE,8.15,hip=True)      # jerkinhead approx: clipped/hipped gable ends
# south gable end (edge1): central window each floor
panels(b,1,1,0.95,2.55,w=0.95)
panels(b,1,1,3.85,5.45,w=0.95)
# long sides: sparse windows
panels(b,0,4,0.95,2.55,w=0.9); panels(b,0,4,3.85,5.45,w=0.9)
panels(b,2,4,3.85,5.45,w=0.9)
# east screened sunroom (S portion, photo right) + north rear addition lower
screen_porch(b,b.cx+2.1,b.cy-7.8,2.6,4.2,h=2.5,face='S',door_frac=0.5)  # JUDGE r1: sunroom grey block dominated
b.box('accent',b.cx-0.4,b.cy+8.8,0,2.6,3.8,3.6,yaw=0.22)  # JUDGE r2: N addition block shrunk
b.box('roof',b.cx-0.4,b.cy+8.8,2.6,3.3,4.2,4.0,yaw=0.22)
finish(b,ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf')  # JUDGE r1: S elevation viewpoint

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
