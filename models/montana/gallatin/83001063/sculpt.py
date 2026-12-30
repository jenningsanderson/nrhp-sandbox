#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83001063 Bozeman National Fish Hatchery -- MANUAL Tier C t2 Gallatin.
# Text+photos read/viewed: 2-story 24x30ft Queen Anne Shingle superintendent house,
# gable apex N/S, U-veranda E, rear (W) 12x20 gable addition, E hip dormer 2 DH,
# W shed dormers, N/S tall DH 2x2/story + circular attic window, brick chimney,
# shiplap 1st / patterned shingles above, wood shingle roof. Bath cottage N/rear
# 10x12 not modeled (no defensible separate footprint identified).
# Match reassigned 456c7b5a (786m from queue pt, 150.7m2 17.2x9.4, h7.1, contains
# 4054 Bridger Canyon Rd; nomination 4050): E-W extent = rear addition+main+veranda.
# Nearest cluster 858b/c138 Fish Hatchery Rd hatchery buildings rejected oversize;
# 1f18/fa01 house-size but h None/4.6, no address, S of complex. Assumptive.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'456c7b5a-4c07-460f-8112-227f54caeade','version':1,
  'outline':[[-110.9787073,45.7057495],[-110.9789244,45.7057525],[-110.9789287,45.705674],[-110.9787102,45.7056681],[-110.9787073,45.7057495]]},
]
footprints.use(FOOTPRINTS, name='Bozeman National Fish Hatchery')
from _big_horn_helpers import band,panels,gable_dormer,win
REF='83001063'; GERS='456c7b5a-4c07-460f-8112-227f54caeade'
b=B(REF,wall=(0.82,0.78,0.68),roof=(0.38,0.33,0.28),trim=(0.92,0.90,0.84),accent=(0.70,0.62,0.50))
b.colors['brick']=(0.55,0.32,0.24)
EAVE=5.5; b.walls(EAVE); band(b,2.85,3.0,'trim',0.07); band(b,0,0.35,'stone',0.07)
for h in (3.6,4.3,5.0): band(b,h,h+0.07,'accent',0.05)  # patterned shingle courses upper
b.gable_roof(EAVE,8.35,axis=[0,1])  # JUDGE r1: lower ridge, dormer was buried  # ridge N-S per text (apex N/S)
b.porch(3,width_frac=0.95,h=3.05,depth=2.4)
for _dy in (-3.4,-1.15,1.15,3.4): b.box('trim',b.cx+10.6,b.cy+_dy,0,2.85,0.2,0.2)  # JUDGE r2: lathed veranda posts  # JUDGE r1: veranda too small  # east U-veranda (front)
gable_dormer(b,b.cx+4.6,b.cy,'E',3.6,5.0,7.3,depth=2.6,nwin=2)  # JUDGE r1: raise/move E dormer out of slope  # E dormer 2 DH
panels(b,0,2,1.0,2.5,w=0.85); panels(b,0,2,3.7,5.1,w=0.85)  # north 2x2
panels(b,2,2,1.0,2.5,w=0.85); panels(b,2,2,3.7,5.1,w=0.85)  # south 2x2
panels(b,3,3,1.0,2.5,w=0.9,door_at=1)  # east front behind veranda
win(b,b.cx+1.5,b.cy+4.55,6.6,7.3,w=0.65)  # circular attic window N (square approx)
win(b,b.cx+1.5,b.cy-4.55,6.6,7.3,w=0.65)  # circular attic window S
b.box('brick',b.cx-3.2,b.cy,7.2,9.3,0.65,0.65)  # chimney between rear dormers
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 83001063 Bozeman National Fish Hatchery): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/456c7b5a-4c07-460f-8112-227f54caeade.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/456c7b5a-4c07-460f-8112-227f54caeade.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
