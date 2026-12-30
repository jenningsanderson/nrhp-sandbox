#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000371 Boyum, John, House, 225 W Sixth St, Hardin -- MANUAL bespoke.
# Evidence read/viewed 2026-12-28: nomination Section 7 + photo (house facing
# south, SW view). 1.5-story Craftsman 1917, square massing, clapboard to
# first-floor headers + shingles above/gable ends, gabled roof, large shed
# dormers S (two pairs 4/1) and N (multi-light + 4/1), full-width screened
# S porch under main roof with door at E end, exposed rafters/knee brackets,
# W main-floor multi-lit windows, small W rear entry c.1921. Garage E rear
# contributing, separate footprint, not modeled.
# Match: reassigned 99c568ec (exact 225 address inside; nearest 4b83757f
# rejected, contains 611 N Cody). Footprint 12.0x12.7m, h5.37 Overture.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'99c568ec-4dae-4231-bddb-1938cbab10ca','version':4,
  'outline':[[-107.6102856,45.7345884],[-107.6102906,45.73448],[-107.610162,45.7344771],[-107.6101585,45.7345538],[-107.6101424,45.7345534],[-107.6101409,45.7345852],[-107.6102856,45.7345884]]},
]
footprints.use(FOOTPRINTS, name='Boyum, John, House')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import band, panels, shed_dormer, screen_porch, win
REF='91000371'; GERS='99c568ec-4dae-4231-bddb-1938cbab10ca'
b=B(REF, wall=(0.88,0.84,0.74), roof=(0.30,0.27,0.24), trim=(0.95,0.93,0.88), accent=(0.42,0.36,0.30))
b.colors['glass']=(0.22,0.26,0.28); b.colors['stone']=(0.58,0.56,0.52); b.colors['door']=(0.25,0.18,0.12)
EAVE,RIDGE=3.30,6.45
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)                    # concrete foundation
band(b,2.55,EAVE,'accent',0.06)                # INDEPENDENT: shingle upper walls/gable ends above clapboard headers (photo dark upper story)
gable_prism(b,b.cx,b.cy,11.7,12.4,EAVE,RIDGE,axis='x',over=0.55,gable_mat='accent')
# S screened porch full width under main roof (photo: door E end, screen band, pale base)
screen_porch(b,-1.2,-6.55,10.6,2.1,h=2.75,face='S',door_frac=0.88)
for _x in (-5.5,-3.3,-1.1,1.1): b.box('trim',_x,-7.72,0.85,2.75,0.22,0.22)  # INDEPENDENT: 4 pale posts / 5 screen panels, not 11 white colonnade stripes
# S shed dormer, two pairs 4/1; N shed dormer smaller
shed_dormer(b,0.2,-4.6,'S',width=5.0,z0=3.85,z1=5.75,depth=2.4,mat='accent',nwin=4)  # INDEPENDENT: dormer ~45% of S facade per photo, was 7.0m/60%
shed_dormer(b,b.cx-0.4,3.6,'N',width=4.8,z0=3.85,z1=5.6,depth=2.2,mat='accent',nwin=2)
# W gable end (e0): multi-lit main floor + upper pair; E edges windows
panels(b,0,3,0.95,2.5,w=1.0)
win(b,-6.15,-1.6,4.3,5.6,w=0.8,yaw=math.pi/2); win(b,-6.15,1.2,4.3,5.6,w=0.8,yaw=math.pi/2)
panels(b,5,3,0.95,2.5,w=0.95)                  # N rear
panels(b,2,2,0.95,2.5,w=0.95)                  # E side
win(b,5.35,2.4,4.2,5.4,w=0.8,yaw=math.pi/2)    # E gable
b.box('accent',0.2,-5.85,4.1,5.6,0.55,0.3)  # dormer centre divider: two pairs
# small W rear entry c.1921, gable roof
b.box('wall',-6.85,3.4,0,2.5,1.5,2.6)
gable_prism(b,-6.85,3.4,1.7,2.8,2.5,3.6,axis='x',over=0.25,gable_mat='accent')
b.box('door',-7.65,3.4,0.05,2.2,0.16,0.9)
# knee brackets under S eave (simple blocks)
for x in (-5.2,-2.6,0,2.6,4.6): b.box('accent',x,-7.35,3.05,3.45,0.18,0.55)
b.extras={'nrhpRef':REF,'overtureBuildingId':GERS,'reviewer':'independent','iterations':4,'scores':{'massingRoof':3.5,'openingsBays':3.5,'features':3.5,'materials':3.5,'footprintFit':3.5}}
finish(b,ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
