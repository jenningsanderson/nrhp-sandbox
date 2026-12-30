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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f835c8e7-3900-4770-bce4-1993d14acc43','version':2,
  'outline':[[-117.8340198,44.774642],[-117.8340199,44.7747339],[-117.8342281,44.7747337],[-117.834228,44.7746418],[-117.8340198,44.774642]]},
]
footprints.use(FOOTPRINTS, name='Rand, Ed, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='81000709'; AZ=325
# Rand, Ed, House, Baker — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Craftsman/Queen Anne rectangular ~30x44ft oriented west 4th St, foundation+ground walls coursed rock-faced tuff stone, outsized gable dormers west/north pedimented cornices exposed purlins console brackets, south dormer pent eave, recessed front/rear porches under main roof stone corner post/railings, wood shingle roof; photos west/south stone ground steep roof big dormers
b=B(REF,wall=(0.62, 0.56, 0.48),roof=(0.4, 0.37, 0.34),trim=(0.92, 0.89, 0.82),accent=(0.48, 0.42, 0.36))
EAVE=3.6; TOTAL=7.4; FRONT=2  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[-1.000,-0.001])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.45,depth=1.9,h=2.75,cols=4)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): ground-story walls are coursed rock-faced tuff stone and dormers are outsized (Sec7/photo); stone ground story and large front dormer added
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
band(b,0,2.3,'stone',0.14)
_x,_y=_front_pt(0.5,-1.3); dormer(b,_x,_y,EAVE+0.3,w=3.4,d=1.8,h=1.9,yaw=math.atan2(-_n[0],-_n[1]))
AZ=235  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Craftsman/Queen Anne rectangular ~30x44ft oriented west 4th St, foundation+ground walls coursed rock-faced tuff stone, outsized gable dormers west/north pedimented cornices exposed purlins console brackets, south dormer pent eave, recessed front/rear porches under main roof stone corner post/railings, wood shingle roof; photos west/south stone ground steep roof big dormers', 'Queue footprint 169m2 height 5.442129611968994 score 71.9 front edge 2 (az 270)'],['Stone texture flat colour; dormer scale simplified', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
