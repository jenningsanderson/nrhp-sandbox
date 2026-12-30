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
 {'gersId':'4803c941-7fa6-4c53-83b6-a3b7de1f31df','version':2,
  'outline':[[-123.3238204,42.4454977],[-123.323741,42.4456421],[-123.3238861,42.4456856],[-123.3239655,42.4455411],[-123.3238204,42.4454977]]},
]
footprints.use(FOOTPRINTS, name='Ahlf, John and Susanna, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='83002154'; AZ=145
# Ahlf, John and Susanna, House, Grants Pass — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Queen Anne 2.5st on high basement ~36x58ft, hip roof wood shingles, hip dormer each facet, channel siding, flared fishscale belt between stories, two-story veranda SE corner turned posts, polygonal bay east, principal facade south/most visible east Sixth St; photos east front double veranda+bay+dormers
b=B(REF,wall=(0.86, 0.82, 0.72),roof=(0.38, 0.34, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.42, 0.32))
EAVE=7.4; TOTAL=10.6; FRONT=0  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.378,0.926])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.5,depth=1.9,h=2.8,cols=4)
porch_front(b,FRONT,width_frac=0.5,depth=1.9,h=5.9,cols=4)  # upper veranda tier
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.55)
band(b,3.85,4.17,'trim',0.13)  # belt course between stories
# Independent review fix (separate reviewer, did not sculpt): pedimented gable crowning east polygonal bay and flared fishscale belt (Sec7/photo) were missing/plain; added bay gablet and accent belt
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
_gablet(b,FRONT,t=0.74,w=2.9,h0=EAVE-0.4,h=TOTAL-0.5)
band(b,3.85,4.35,'accent',0.17)
AZ=33  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Queen Anne 2.5st on high basement ~36x58ft, hip roof wood shingles, hip dormer each facet, channel siding, flared fishscale belt between stories, two-story veranda SE corner turned posts, polygonal bay east, principal facade south/most visible east Sixth St; photos east front double veranda+bay+dormers', 'Queue footprint 223m2 height 6.745548725128174 score 72.8 front edge 0 (az 90)'],['Bargeboard/dentil ornament schematic', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
