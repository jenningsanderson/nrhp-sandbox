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
 {'gersId':'42681143-01bf-40e1-b999-56e55421f3d0','version':4,
  'outline':[[-123.3819293,43.120542],[-123.3817993,43.1205402],[-123.3817965,43.1206458],[-123.3819292,43.1206477],[-123.3819298,43.1206262],[-123.3819928,43.120627],[-123.3819945,43.1205644],[-123.3819287,43.1205635],[-123.3819293,43.120542]]},
]
footprints.use(FOOTPRINTS, name="Miller's Mountain House")
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='84000129'; AZ=145
# Miller's Mountain House, Roseburg — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: c1860 story-and-half double-plan 36.5x26.5ft faces east, box construction vertical boards + horizontal shiplap, double-pitched roof ridge length structure 30deg lower/60deg upper pitches cedar then asphalt shingles; photos east elevation long porch posts under sweeping roof chimney
b=B(REF,wall=(0.87, 0.84, 0.76),roof=(0.42, 0.38, 0.34),trim=(0.94, 0.92, 0.87),accent=(0.52, 0.44, 0.36))
EAVE=3.4; TOTAL=6.2; FRONT=1  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0.019,1.000])  # double-pitch/gambrel approximated footprint gable
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.92,depth=1.9,h=2.75,cols=7)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): double-pitched roof (30deg lower / 60deg upper, Sec7/photo) was a single gable and porch has seven columns (was five); upper steep roof tier added, porch columns corrected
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
gable_prism(b,b.cx,b.cy,11.5,5.2,(EAVE+TOTAL)/2,TOTAL+0.55,axis='y',over=0.3)
AZ=54  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: c1860 story-and-half double-plan 36.5x26.5ft faces east, box construction vertical boards + horizontal shiplap, double-pitched roof ridge length structure 30deg lower/60deg upper pitches cedar then asphalt shingles; photos east elevation long porch posts under sweeping roof chimney', 'Queue footprint 162m2 height 4.256025791168213 score 71.6 front edge 1 (az 90)'],['Double-pitch approximated gambrel', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
