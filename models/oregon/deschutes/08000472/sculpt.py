# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'2590b6a2-012d-43e4-b849-96939b78baba','version':2,
  'outline':[[-121.32521,44.061551],[-121.32529,44.061475],[-121.325152,44.061399],[-121.325072,44.061475],[-121.32521,44.061551]]},
]
footprints.use(FOOTPRINTS, name='Wienecke, Emil and Ottilie, House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='08000472'; AZ=135
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 1.5st stucco rect 28x36ft longitudinal gable large flush side gable dormers cornice returns, SE front hip porch stucco columns parapet planters, 6/1 sash symmetrical, brick chimney, photo SE front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.38, 0.34, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.45, 0.4, 0.34))
EAVE=4.6; TOTAL=8.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',axis=[0.707,0.707])
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.48,2.5,3.1,4)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): SE hip porch enlarged, flush side-gable dormers emphasized per Sec7/SE photo
gablet(b,FRONT,0.28,3.2,3.4,8.2); gablet(b,FRONT,0.72,3.2,3.4,8.2)
finish(b,EAVE,TOTAL,['1.5st stucco rect 28x36ft longitudinal gable large flush side gable dormers cornice returns, SE front hip porch stucco columns parapet planters, 6/1 sash symmetrical, brick chimney, photo SE front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
