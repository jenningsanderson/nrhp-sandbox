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
REF='82003721'; AZ=55
# Pi Beta Phi Sorority House, Corvallis — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: French Provincial sorority 3.5st rectangular oriented north Harrison Blvd, steep-sided high hipped roof wall dormers eave lines wrought-iron crest, rough off-white brick running bond dentillated belt ground story, entrance recessed round portal arch dentillated surround, massive end chimney corbelled cap cartouche, 12-pane casements; photos north/east steep hip brick dormers chimney
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.48, 0.42, 0.36))
EAVE=7.2; TOTAL=12.0; FRONT=7  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-1.000,-0.009])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,3,EAVE,spacing=3.2,w=0.95,arch=True,storefront=False,win_h=1.55)
dormers_front(b,FRONT,3,EAVE,TOTAL)
# ridge cresting in independent review
chimneys(b,2,TOTAL+0.55)
band(b,3.74,4.06,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): floating front cresting moved to ridge, round portal arch entrance and massive end chimney (Sec7/photo) added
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
_arch(b,FRONT,t=0.5,w=2.6,h0=0.1,h1=3.6)
_x,_y=_front_pt(0.08,0.5); b.box('brick',_x,_y,0,TOTAL+0.9,1.6,1.3,yaw=_yaw)
for _k in range(7):
 b.box('trim',b.cx-4.8+_k*1.6,b.cy,TOTAL-0.1,TOTAL+0.55,0.95,0.12)
AZ=146  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: French Provincial sorority 3.5st rectangular oriented north Harrison Blvd, steep-sided high hipped roof wall dormers eave lines wrought-iron crest, rough off-white brick running bond dentillated belt ground story, entrance recessed round portal arch dentillated surround, massive end chimney corbelled cap cartouche, 12-pane casements; photos north/east steep hip brick dormers chimney', 'Queue footprint 354m2 height 7.23655366897583 score 71.3 front edge 7 (az 0)'],['Wavy thatch-effect shingles flat colour', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
