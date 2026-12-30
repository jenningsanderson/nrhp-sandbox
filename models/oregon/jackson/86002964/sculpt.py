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
 {'gersId':'7eaaeca4-ee7a-4e0d-98bc-5ae093c60b18','version':3,
  'outline':[[-122.7093352,42.1971246],[-122.7093498,42.1971278],[-122.7093719,42.1970718],[-122.7093572,42.1970686],[-122.7093065,42.1970577],[-122.7092145,42.1970378],[-122.7091675,42.1971571],[-122.7092434,42.1971735],[-122.7092329,42.1971999],[-122.7092989,42.1972142],[-122.7093093,42.1971878],[-122.7093102,42.1971879],[-122.7093352,42.1971246]]},
]
footprints.use(FOOTPRINTS, name='Kane, E. C., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='86002964'; AZ=55
# Kane, E. C., House, Ashland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Italianate/Eastlake 1st wood frame L-plan rear ell, horizontal channel siding cross-gable roof boxed eaves, gable ends vertical tongue-groove knee brackets eave trusses pendants, parlor bay hip roof, front gable polygonal bracketed window bay, oriented northeast B St; photos north front bay+porch+gables channel siding
b=B(REF,wall=(0.86, 0.83, 0.74),roof=(0.36, 0.33, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.43, 0.35))
EAVE=3.8; TOTAL=6.0; FRONT=6  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.278,0.961])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.42,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,1,EAVE,side=0.74,size=2.7)
# Independent review fix (separate reviewer, did not sculpt): cross-gable front framing polygonal bay (Sec7/photo) was a plain gable slope; front gablet and hip-roofed parlor bay added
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
_gablet(b,FRONT,t=0.55,w=3.2,h0=2.2,h=TOTAL-0.3)
_x,_y=_front_pt(0.74,0.8); cone(b,_x,_y,1.9,3.3,4.6,'roof',n=6)
AZ=129  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Italianate/Eastlake 1st wood frame L-plan rear ell, horizontal channel siding cross-gable roof boxed eaves, gable ends vertical tongue-groove knee brackets eave trusses pendants, parlor bay hip roof, front gable polygonal bracketed window bay, oriented northeast B St; photos north front bay+porch+gables channel siding', 'Queue footprint 195m2 height 5.175180435180664 score 72.2 front edge 6 (az 0)'],['Cross gable simplified', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
