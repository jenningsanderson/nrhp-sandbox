#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000380 Sullivan, James J., House, 220 W Third St, Hardin -- MANUAL bespoke.
# Evidence read/viewed 2026-12-28: Section 7 + photo (NW view, street N).
# 1.5-story Craftsman, weatherboard, gable wood-shingle roof exposed rafters/
# knee brackets, NE + SW gabled dormers each two 4/1, front porch under main
# roof projecting at NW corner, screened, decorative brick columns at three
# exposed corners, two brick corbelled chimneys opposite corners, rear porch
# under main roof, gambrel basement entry at rear.
# Match: reassigned ba3a2eb3 (exact 220 address inside; nearest c4ef3e49
# 534m2 merged rejected, contains 214 N Crow).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ba3a2eb3-eeb2-415a-941b-2b11e08275e3','version':4,
  'outline':[[-107.6099108,45.7310971],[-107.6099103,45.731081],[-107.609823,45.7310825],[-107.6098273,45.7312034],[-107.6099763,45.7312008],[-107.6099725,45.731096],[-107.6099108,45.7310971]]},
]
footprints.use(FOOTPRINTS, name='Sullivan, James J., House')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import band, panels, gable_dormer, screen_porch, win
REF='91000380'; GERS='ba3a2eb3-eeb2-415a-941b-2b11e08275e3'
b=B(REF, wall=(0.88,0.84,0.73), roof=(0.33,0.30,0.26), trim=(0.94,0.92,0.86), accent=(0.58,0.50,0.40))
b.colors['glass']=(0.20,0.26,0.30); b.colors['stone']=(0.60,0.58,0.53); b.colors['brick']=(0.56,0.33,0.25); b.colors['door']=(0.26,0.19,0.12)
EAVE,RIDGE=3.45,6.85
b.walls(EAVE,mat='wall')
band(b,0,0.6,'stone',0.07)
gable_prism(b,b.cx,b.cy,12.0,13.6,EAVE,RIDGE,axis='x',over=0.38,gable_mat='wall')  # JUDGE overhang spike reduced
# NE dormer (N slope E) + SW dormer (S slope W), gabled, two 4/1 each
gable_dormer(b,2.4,5.6,'N',width=3.8,z0=3.8,z1=5.85,depth=2.8,mat='wall',nwin=2)  # INDEPENDENT: NE dormer inset from E gable per photo, was at corner behind chimney
gable_dormer(b,-2.8,-3.9,'S',width=3.8,z0=3.8,z1=5.85,depth=2.8,mat='wall',nwin=2)
# NW front porch: screened, projecting N at W end, gable porch roof, brick columns
screen_porch(b,-3.4,8.55,5.6,1.9,h=2.75,face='N',door_frac=0.30)
gable_prism(b,-3.4,8.55,5.9,2.3,2.95,4.35,axis='y',over=0.3,gable_mat='wall')  # INDEPENDENT: porch gable more prominent per photo
for x,y in [(-6.05,9.35),(-0.75,9.35),(-6.05,7.85)]:
    b.box('brick',x,y,0,2.95,0.42,0.42)         # INDEPENDENT: brick porch columns slimmer, were red slabs obscuring screen
for _x in (-5.2,-3.9,-2.6,-1.3): b.box('trim',_x,9.62,0.85,2.75,0.22,0.22)  # INDEPENDENT: 4 pale screen posts, not thick white stripes
# N front windows E of porch, E/W gable paired upper + main, S rear porch windows
win(b,1.6,8.85,0.95,2.55,w=0.9); win(b,3.0,8.85,0.95,2.55,w=0.9); win(b,4.9,8.85,0.95,2.55,w=0.9)
panels(b,2,3,0.95,2.55,w=0.9)                  # E side
win(b,6.25,1.2,4.25,5.5,w=0.8,yaw=math.pi/2); win(b,6.25,2.8,4.25,5.5,w=0.8,yaw=math.pi/2)
panels(b,4,3,0.95,2.55,w=0.9)                  # W side
win(b,-6.05,1.2,4.25,5.5,w=0.8,yaw=math.pi/2); win(b,-6.05,2.8,4.25,5.5,w=0.8,yaw=math.pi/2)
panels(b,1,3,0.95,2.55,w=0.9,door_at=0)        # S rear
# gambrel basement entry rear (S): small steep box
b.box('wall',4.6,-5.15,0,1.7,1.6,1.3); gable_prism(b,4.6,-5.15,1.8,1.5,1.7,2.7,axis='y',over=0.2,gable_mat='wall')
# chimneys opposite corners (NE + SW), corbelled
for x,y in [(5.2,6.2),(-4.6,-2.2)]:  # render2 NE chimney off dormer
    b.box('brick',x,y,4.6,7.15,0.62,0.62); b.box('brick',x,y,7.0,7.3,0.8,0.8)  # INDEPENDENT: chimneys slimmer/lower per photo, were chunky caps
for x in (-5.0,-2.0,1.0,4.0): b.box('accent',x,9.05,3.0,3.45,0.18,0.55)  # knee brackets N
b.extras={'nrhpRef':REF,'overtureBuildingId':GERS,'reviewer':'independent','iterations':4,'scores':{'massingRoof':3.5,'openingsBays':3.0,'features':4.0,'materials':3.5,'footprintFit':3.0}}
finish(b,ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
