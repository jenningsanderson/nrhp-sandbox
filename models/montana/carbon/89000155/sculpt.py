#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000155 Lockhart, Caroline, Ranch, Davis Creek -- MANUAL bespoke (main house).
# Evidence read/viewed 2026-12-28: Section 7 + photos (main house long log
# elevation with ell, limestone chimney, bunk/store). 12-room single-story log
# house, central block ells either end, gable wood-shingle roof, logs chinked
# mortar, limestone chimney/fireplace west end living room c.1930, 4/4 windows.
# 14 contributing resources; main house only modeled.
# Match: reassigned fb772406 168.3m2 irregular (contains 246 Deadman Creek Rd);
# nearest f1e78fff cabin-scale rejected as outbuilding.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fb772406-3f83-4c9f-b860-cfb83b9840f8','version':4,
  'outline':[[-108.2403056,45.138001],[-108.2403156,45.1380222],[-108.2404049,45.1380012],[-108.2403727,45.1379331],[-108.2401772,45.137979],[-108.2401523,45.1379263],[-108.2400895,45.137941],[-108.2401366,45.1380407],[-108.2403056,45.138001]]},
]
footprints.use(FOOTPRINTS, name='Lockhart, Caroline, Ranch')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import band, panels, win
REF='89000155'; GERS='fb772406-3f83-4c9f-b860-cfb83b9840f8'
b=B(REF, wall=(0.42,0.32,0.22), roof=(0.30,0.26,0.22), trim=(0.55,0.48,0.38), accent=(0.30,0.22,0.15))
b.colors['glass']=(0.18,0.22,0.24); b.colors['stone']=(0.52,0.48,0.42); b.colors['door']=(0.24,0.17,0.11); b.colors['brick']=(0.52,0.48,0.42)
EAVE,RIDGE=2.70,4.85
b.walls(EAVE,mat='wall')
band(b,0,0.35,'stone',0.08)                    # stone foundation
for z in (0.55,0.95,1.35,1.75,2.15,2.5):  # INDEP JUDGE denser log courses + light mortar chink
    band(b,z,z+0.10,'trim',0.06)
# main gable along long E-W axis + ell gables at both ends (N ell E, S ell W per text/photo)
gable_prism(b,-0.5,0.6,19.5,7.6,EAVE,4.35,axis='x',over=0.3,gable_mat='accent',yaw=0.30)  # INDEP JUDGE render4: was huge slab overhanging walls (photo1 low roof hugs log walls)  # JUDGE render3: plan rotated ~19deg, S wall diagonal NE
gable_prism(b,9.3,0.4,4.8,9.2,EAVE,4.15,axis='y',over=0.3,gable_mat='accent',yaw=0.30)  # INDEP JUDGE ell roof hugs walls   # east/north ell
# limestone chimney west end (photo: massive stone stack)
b.colors['stone']=(0.42,0.38,0.33)  # INDEP JUDGE limestone darker, was pale detached tower
b.box('stone',-10.55,-1.55,0,5.05,1.1,1.5,yaw=0.30)  # INDEP JUDGE attached west-end stack (photo5), slimmer/lower
b.box('stone',-10.55,-1.55,5.05,5.28,0.9,1.25,yaw=0.30)
# south long elevation: doors + 4/4 windows (photo1)
for xx in (-6.5,0.5):
    yy=-5.62+0.34*(xx+9.5); b.box('trim',xx,yy,0.0,2.25,1.15,0.20,yaw=0.33); b.box('door',xx+0.04,yy-0.10,0.05,2.15,0.95,0.20,yaw=0.33)
for xx in (-5.2,-3.4,1.8,3.6,5.6):  # INDEP JUDGE denser 4/4 rhythm (photo1), was 2 sparse slits
    win(b,xx,-5.72+0.34*(xx+9.5),1.05,2.15,w=0.9,yaw=0.33)  # JUDGE: on diagonal S wall
win(b,8.8,-5.9,1.05,2.15,w=0.9,yaw=0.33)  # east ell S window
# north elevation windows (inferred rhythm, labelled in review)
for xx in (-7.5,-2.5,2.5):
    win(b,xx,4.35+0.20*xx,1.05,2.15,w=0.9,yaw=0.20)  # north diagonal wall
# ell end windows
win(b,12.35,0.4,1.05,2.15,w=0.9,yaw=math.pi/2)
win(b,-12.0,-2.8,1.05,2.15,w=0.85,yaw=math.pi/2)
finish(b,ROOT/f'models/montana/carbon/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/carbon/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
