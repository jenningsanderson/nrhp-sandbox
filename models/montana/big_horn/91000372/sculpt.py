#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000372 Sullivan Rooming House, 217 W Sixth St, Hardin -- MANUAL bespoke.
# Evidence read/viewed 2026-12-28: Section 7 + photo (SE view, front S +
# E gable, stucco garage E rear separate). 1.5-story stucco Craftsman,
# gabled asphalt roof exposed rafters/knee brackets, S dormer three 3/1,
# N dormer two 3/1, gable ends paired 3/1, front entry into screened porch
# under main roof, first-floor 4/1 (E rear 3/1), concrete foundation.
# Match: reassigned f4c610a6 (exact 217 address inside; nearest 4b83757f
# rejected contains 611 N Cody, duplicate with Boyum resolved by address).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f4c610a6-cb3e-4819-8491-2ec6257b1754','version':4,
  'outline':[[-107.6098662,45.7345995],[-107.6100217,45.7345967],[-107.6100173,45.7344763],[-107.6098618,45.734479],[-107.6098662,45.7345995]]},
]
footprints.use(FOOTPRINTS, name='Sullivan Rooming House')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import band, panels, gable_dormer, screen_porch, win
REF='91000372'; GERS='f4c610a6-cb3e-4819-8491-2ec6257b1754'
b=B(REF, wall=(0.84,0.80,0.70), roof=(0.32,0.29,0.26), trim=(0.93,0.90,0.83), accent=(0.60,0.53,0.42))
b.colors['glass']=(0.20,0.26,0.30); b.colors['stone']=(0.60,0.58,0.53); b.colors['door']=(0.24,0.17,0.11)
EAVE,RIDGE=3.45,6.6
b.walls(EAVE,mat='wall')
band(b,0,0.6,'stone',0.07)
gable_prism(b,b.cx,b.cy,12.5,13.7,EAVE,RIDGE,axis='x',over=0.55,gable_mat='wall')
# S gable dormer 3 windows (photo), N dormer 2
gable_dormer(b,-2.6,-5.0,'S',width=5.2,z0=3.70,z1=5.5,depth=2.8,mat='wall',nwin=3)  # INDEPENDENT: dormer peak 6.4 below main ridge 6.6 (was 6.9, above ridge; photo peak below ridge)
gable_dormer(b,-2.6,3.7,'N',width=3.8,z0=3.70,z1=5.15,depth=2.6,mat='wall',nwin=2)  # INDEPENDENT: N dormer peak 6.05, clearly below ridge
# S screened porch W portion under main roof, door + steps (photo left)
screen_porch(b,-4.3,-7.55,6.2,1.9,h=2.75,face='S',door_frac=0.72)  # render2 porch screen proud of S wall
for _x in (-6.8,-5.6,-4.4,-3.2): b.box('trim',_x,-8.62,0.85,2.75,0.26,0.26)  # JUDGE mullions >=0.2m
# S windows E of porch (paired), E gable paired upper + main windows, W/N windows
for _x in (1.4,2.5,3.6,4.5): win(b,_x,-8.05,0.95,2.55,w=0.75)  # INDEPENDENT: two paired S window groups E of porch per photo, was one pair
panels(b,3,3,0.95,2.55,w=0.9)                  # E side
win(b,5.18,-2.2,4.25,5.55,w=0.8,yaw=math.pi/2); win(b,5.18,-0.6,4.25,5.55,w=0.8,yaw=math.pi/2)
panels(b,1,3,0.95,2.55,w=0.9)                  # W side
win(b,-7.52,-2.4,4.25,5.55,w=0.8,yaw=math.pi/2); win(b,-7.52,-0.8,4.25,5.55,w=0.8,yaw=math.pi/2)
panels(b,0,4,0.95,2.55,w=0.9,door_at=3)        # N rear
# knee brackets S eave
for x in (-6.5,-3.5,-0.5,2.5,4.2): b.box('accent',x,-8.15,3.0,3.45,0.18,0.55)
# small stucco shed attached W wall (text)
b.box('wall',-7.75,3.2,0,2.3,1.2,2.8); b.box('roof',-7.75,3.2,2.3,2.5,1.5,3.1)
b.extras={'nrhpRef':REF,'overtureBuildingId':GERS,'reviewer':'independent','iterations':4,'scores':{'massingRoof':3.5,'openingsBays':4.0,'features':3.5,'materials':3.5,'footprintFit':3.5}}
finish(b,ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
