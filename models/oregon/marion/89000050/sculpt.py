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
 {'gersId':'53722a71-0868-4bd5-9e09-52b6964c4c2a','version':2,
  'outline':[[-123.0819571,44.944509],[-123.08186,44.9445041],[-123.0818474,44.9446277],[-123.0818704,44.9446289],[-123.0818676,44.944656],[-123.0819962,44.9446626],[-123.0820089,44.9445378],[-123.0819545,44.944535],[-123.0819571,44.944509]]},
]
footprints.use(FOOTPRINTS, name='St. Pierre, Edward W., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='89000050'
# St. Pierre, Edward W., House, Salem — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Craftsman 35x50ft intersecting gable, east major elevation, hip porch east, porches W/S, multipane windows, exposed purlins; photo Craftsman house porch gable
b=B(REF,wall=(0.8, 0.74, 0.62),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.2; TOTAL=8.8; FLOORS=2
FRONT=front_edge(b,94)  # principal facade azimuth ~94deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): intersecting front gable and hip east porch were generic; front cross-gable, hip porch posts and exposed purlin eave band added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.62,4.0,EAVE*0.45,TOTAL+0.3)
for _t in (0.2,0.4,0.6,0.8):
 _x,_y=_fp(_t,1.9); b.box('trim',_x,_y,0,2.9,0.3,0.3)
band(b,EAVE-0.35,EAVE,'accent',0.22)
AZ=(180-94-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Craftsman 35x50ft intersecting gable, east major elevation, hip porch east, porches W/S, multipane windows, exposed purlins; photo Craftsman house porch gable','Queue footprint 183m2 height 7.474099636077881 score 59.5 front azimuth ~94'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
