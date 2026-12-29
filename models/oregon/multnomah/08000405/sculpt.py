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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='08000405'; AZ=325
# Jorgensen, Victor H. and Marta, House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Spanish Colonial Revival/Moderne Brookman, hand-troweled stucco cedar-shingle cross-gable roof, faces west appears 1.5st street split-level six levels, long side-gable volume cross-gables largest garage projecting front dividing entrance/auto sections, entrance courtyard; photos west stucco gables garage wing chimney
b=B(REF,wall=(0.78, 0.7, 0.6),roof=(0.44, 0.38, 0.32),trim=(0.9, 0.86, 0.78),accent=(0.42, 0.36, 0.3))
EAVE=4.6; TOTAL=7.0; FRONT=6  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.366,-0.931])  # footprint-following gable, ridge parallel front
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.3,depth=1.9,h=2.75,cols=4)
chimneys(b,1,TOTAL+0.55)
dormers_front(b,FRONT,1,EAVE,TOTAL)
# Independent review fix (separate reviewer, did not sculpt): largest cross-gable houses garage projecting from front with round window (Sec7/photo); front garage gablet and round window added
from _oregon_review_helpers import gablet as _gablet, arch_front as _arch, bay as _bay2
def _edge_az(_target):
 _best=None
 for _i,(_a,_c) in enumerate(b.edges()):
  _nn,_L=b.outward(_a,_c); _eaz=math.degrees(math.atan2(_nn[0],_nn[1]))%360
  _d=min(abs(_eaz-_target),360-abs(_eaz-_target))
  if _best is None or _d<_best[0]: _best=(_d,_i)
 return _best[1]
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _front_pt(_t,_off=0):
 return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_gablet(b,FRONT,t=0.5,w=3.6,h0=1.8,h=TOTAL-0.3)
_x,_y=_front_pt(0.5,0.55); prism(b,_x,_y,0.55,4.4,5.5,'glass',n=12)
AZ=256  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Spanish Colonial Revival/Moderne Brookman, hand-troweled stucco cedar-shingle cross-gable roof, faces west appears 1.5st street split-level six levels, long side-gable volume cross-gables largest garage projecting front dividing entrance/auto sections, entrance courtyard; photos west stucco gables garage wing chimney', 'Queue footprint 242m2 height 6.1 score 71.8 front edge 6 (az 270)'],['Split levels/rear modern elevations not modelled', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
