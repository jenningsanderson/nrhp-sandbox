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
 {'gersId':'8fad5d16-3f00-4d80-948f-16b9162b0cdf','version':3,
  'outline':[[-122.9566152,42.3776308],[-122.9564642,42.3775426],[-122.956462,42.3775446],[-122.9564276,42.3775245],[-122.9564094,42.3775416],[-122.9563359,42.3774987],[-122.9562854,42.3775463],[-122.9563482,42.377583],[-122.9563147,42.3776145],[-122.9563584,42.3776401],[-122.9563445,42.3776532],[-122.9564127,42.377693],[-122.9563904,42.377714],[-122.9564139,42.3777277],[-122.9564371,42.3777059],[-122.9564981,42.3777416],[-122.9565314,42.3777103],[-122.9565356,42.3777128],[-122.9565706,42.3776799],[-122.9565659,42.3776772],[-122.9566152,42.3776308]]},
]
footprints.use(FOOTPRINTS, name='Driver, E. Raymond, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='90000372'; AZ=235
# Driver, E. Raymond, House, Central Point — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Period Colonial 2st rectangular 87x34ft wood shingle siding gable roof metal re-cover oxidized, symmetrical small-paned windows shutters fanlights sidelights pilasters, south facade recessed entrance pilasters entablature elliptical leaded transom, brick chimneys north+south end addition, boxed cornices fretwork; photos south shingle facade metal gable entrance oval window
b=B(REF,wall=(0.66, 0.6, 0.52),roof=(0.55, 0.56, 0.55),trim=(0.94, 0.92, 0.86),accent=(0.36, 0.4, 0.36))
EAVE=6.4; TOTAL=9.2; FRONT=0  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.787,-0.618])  # footprint-following gable, ridge parallel front
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
# recessed entrance entablature in independent review
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): pediment was at eave; Sec7/photo entrance is recessed with pilasters/entablature and elliptical transom/oval window - eave pediment removed, entrance entablature and oval window added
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
_x,_y=_front_pt(0.5,0.55); b.box('trim',_x,_y,2.9,3.45,3.4,1.1,yaw=_yaw)
_x,_y=_front_pt(0.5,0.22); prism(b,_x,_y,0.5,4.6,5.6,'glass',n=12)
AZ=287  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Period Colonial 2st rectangular 87x34ft wood shingle siding gable roof metal re-cover oxidized, symmetrical small-paned windows shutters fanlights sidelights pilasters, south facade recessed entrance pilasters entablature elliptical leaded transom, brick chimneys north+south end addition, boxed cornices fretwork; photos south shingle facade metal gable entrance oval window', 'Queue footprint 364m2 height 5.75883150100708 score 71.7 front edge 0 (az 180)'],['Guest house separate not modelled; shutters omitted', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
