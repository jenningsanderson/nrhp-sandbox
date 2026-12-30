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
 {'gersId':'41e43851-c339-44f6-8439-67ce7f7e9fd6','version':2,
  'outline':[[-122.6539007,45.5156776],[-122.6538992,45.5156885],[-122.6539733,45.5156881],[-122.653975,45.5156802],[-122.6540569,45.5156797],[-122.6540573,45.5155876],[-122.6538622,45.5155873],[-122.6538621,45.5155844],[-122.653858,45.5155805],[-122.653852,45.5155777],[-122.6538384,45.515578],[-122.6538326,45.51558],[-122.6538252,45.515589],[-122.6538254,45.5155967],[-122.6538394,45.5156033],[-122.6538378,45.5156661],[-122.6538578,45.5156774],[-122.6539007,45.5156776]]},
]
footprints.use(FOOTPRINTS, name='Hawthorne, Rachel Louise, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='89000090'; AZ=145
# Hawthorne, Rachel Louise, House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Queen Anne asymmetrical, hip roof E-W axis intersected north gable over polygonal bay, jerkinhead dormer horseshoe window on 2st polygonal bay east front, belvedere hip-on-hip above entrance, wrap-around porch SE spindlework frieze turned columns round conical-roof appendage, shiplap 1st/patterned shingles 2nd, 3 brick chimneys; photos east front porch+round appendage+bay+belvedere
b=B(REF,wall=(0.6, 0.52, 0.44),roof=(0.32, 0.3, 0.29),trim=(0.92, 0.89, 0.82),accent=(0.42, 0.34, 0.28))
EAVE=6.6; TOTAL=10.4; FRONT=13  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[1.000,0.018])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.62,depth=1.9,h=2.75,cols=4)
tower_corner(b,FRONT,side=-1,size=2.6,h=3.4,roof_h=2.4,octagon=True)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,3,TOTAL+0.55)
band(b,3.43,3.75,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): main hip axis is east-west (Sec7), script axis was north-south; axis corrected and belvedere with hip-on-hip roof above entrance added (photo)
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
_x,_y=_front_pt(0.42,-1.8); b.box('wall',_x,_y,EAVE-0.6,EAVE+1.5,2.6,2.6,yaw=_yaw); b.box('glass',_x+_n[0]*1.35,_y+_n[1]*1.35,EAVE-0.1,EAVE+1.1,1.9,0.12,yaw=_yaw); cone(b,_x,_y,2.1,EAVE+1.5,TOTAL+1.3,'roof',n=4)
AZ=54  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Queen Anne asymmetrical, hip roof E-W axis intersected north gable over polygonal bay, jerkinhead dormer horseshoe window on 2st polygonal bay east front, belvedere hip-on-hip above entrance, wrap-around porch SE spindlework frieze turned columns round conical-roof appendage, shiplap 1st/patterned shingles 2nd, 3 brick chimneys; photos east front porch+round appendage+bay+belvedere', 'Queue footprint 182m2 height 7.9007673263549805 score 72.7 front edge 13 (az 90)'],['Belvedere approximated dormers; spindlework schematic', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
