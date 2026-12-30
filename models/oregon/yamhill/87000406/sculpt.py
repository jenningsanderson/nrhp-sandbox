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
 {'gersId':'4b22f351-d504-40ca-b55a-0e197e901385','version':4,
  'outline':[[-123.0789011,45.2191556],[-123.0787946,45.2192013],[-123.0788541,45.2192702],[-123.078896,45.2192523],[-123.0789246,45.2192854],[-123.0789892,45.2192577],[-123.0789011,45.2191556]]},
]
footprints.use(FOOTPRINTS, name='Sigler House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='87000406'; AZ=235
# Sigler House, Dayton — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination survey: Queen Anne 1904 irregular 1.5st 28x42ft two irregular front bays, beveled horizontal siding fancy-cut shingles gable ends, hip roof gable projections boxed eaves returns, 1-over-1 sash lambs-tongues, multipane stained glass centre front, front porch turned columns wood railing; photo hip+gables porch bay
b=B(REF,wall=(0.85, 0.82, 0.73),roof=(0.34, 0.32, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.43, 0.35))
EAVE=5.0; TOTAL=8.2; FRONT=0  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.856,0.518])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.5,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
chimneys(b,1,TOTAL+0.55)
dormers_front(b,FRONT,1,EAVE,TOTAL)
# Independent review fix (separate reviewer, did not sculpt): hip roof has gable projections and multipane stained-glass centre front window (Sec7/photo); front gablet and centre window added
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
_gablet(b,FRONT,t=0.5,w=3.0,h0=3.4,h=TOTAL-0.5)
_x,_y=_front_pt(0.5,0.2); b.box('accent',_x,_y,3.6,5.0,1.1,0.14,yaw=_yaw)
AZ=356  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination survey: Queen Anne 1904 irregular 1.5st 28x42ft two irregular front bays, beveled horizontal siding fancy-cut shingles gable ends, hip roof gable projections boxed eaves returns, 1-over-1 sash lambs-tongues, multipane stained glass centre front, front porch turned columns wood railing; photo hip+gables porch bay', 'Queue footprint 113m2 height 5.031591415405273 score 72.3 front edge 0 (az 180)'],['Survey text brief; stained glass not literal', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
