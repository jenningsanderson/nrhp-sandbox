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
 {'gersId':'17560731-add7-4d11-a335-ea128a54690b','version':1,
  'outline':[[-122.6987235,45.5045033],[-122.6988104,45.5044843],[-122.6988063,45.5044751],[-122.6988467,45.5044672],[-122.6988504,45.5044765],[-122.698924,45.504462],[-122.6988989,45.5044075],[-122.698826,45.5044241],[-122.6988322,45.5044376],[-122.698793,45.5044465],[-122.6987869,45.5044332],[-122.6987931,45.5044322],[-122.6987858,45.5044105],[-122.6987795,45.5044118],[-122.6987554,45.504355],[-122.6986694,45.5043718],[-122.6986921,45.5044289],[-122.6986792,45.5044389],[-122.6986859,45.5044546],[-122.6987035,45.5044582],[-122.6987235,45.5045033]]},
]
footprints.use(FOOTPRINTS, name='Bates, John M. and Elizabeth, House No. 1')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='90000846'; AZ=325
# Bates, John M. and Elizabeth, House No. 1, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Pipes design 2st over full basement terraced hillside, steep hip roof hidden gutter, dominant oversized brick chimney, stucco/rough cement wood frame, regular horizontal 4-light casements, west front rectangular 2st projecting bay recessed entry, east 3-sided bay, garage ell street level; photos stucco steep hip projecting bay casements
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.34, 0.31, 0.29),trim=(0.93, 0.9, 0.84),accent=(0.52, 0.34, 0.27))
EAVE=6.2; TOTAL=9.4; FRONT=13  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.287,-0.958])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
bay_front(b,FRONT,2,EAVE,side=0.5,size=3.2)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): dominant oversized brick chimney (Sec7/photo) was a normal chimney; oversized chimney mass added through steep hip roof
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
b.box('brick',b.cx+1.2,b.cy+0.8,TOTAL-3.2,TOTAL+1.5,1.7,1.4)
b.box('trim',b.cx+1.2,b.cy+0.8,TOTAL+1.25,TOTAL+1.5,1.95,1.65)
AZ=252  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Pipes design 2st over full basement terraced hillside, steep hip roof hidden gutter, dominant oversized brick chimney, stucco/rough cement wood frame, regular horizontal 4-light casements, west front rectangular 2st projecting bay recessed entry, east 3-sided bay, garage ell street level; photos stucco steep hip projecting bay casements', 'Queue footprint 159m2 height 6.5 score 72.1 front edge 13 (az 270)'],['Terraced siting/garage level not modelled', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
