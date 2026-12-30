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
 {'gersId':'c0b62296-8f66-4b50-94e0-d83ba19fd55f','version':3,
  'outline':[[-122.7077296,42.1935878],[-122.7076225,42.1937333],[-122.7076907,42.1937609],[-122.7076817,42.1937731],[-122.7078036,42.1938224],[-122.7079024,42.1936882],[-122.7077929,42.193644],[-122.7078102,42.1936204],[-122.7077296,42.1935878]]},
]
footprints.use(FOOTPRINTS, name='Carter, E. V., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='79002065'; AZ=235
# Carter, E. V., House, Ashland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Queen Anne 1.5st wood frame 35ft front x55ft side, hipped roof with deck + four gables, hipped dormers, wood shingles, entrance porch duplicating roof (gable from hip), two bay windows one angling front corner, segmental-arch sash; photos south front gable+porch+bay, east bay
b=B(REF,wall=(0.86, 0.82, 0.72),roof=(0.42, 0.38, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.4, 0.3))
EAVE=3.9; TOTAL=7.2; FRONT=5  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.880,-0.476])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.4,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,1,EAVE,side=0.74,size=2.7)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (merged footprint); front gable extending from hip roof (entrance porch duplicates roof, Sec7/photo) added as gablet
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
_gablet(b,FRONT,t=0.5,w=3.0,h0=2.6,h=TOTAL-0.4)
AZ=297  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Queen Anne 1.5st wood frame 35ft front x55ft side, hipped roof with deck + four gables, hipped dormers, wood shingles, entrance porch duplicating roof (gable from hip), two bay windows one angling front corner, segmental-arch sash; photos south front gable+porch+bay, east bay', 'Queue footprint 316m2 height 4.682323932647705 score 73.0 front edge 5 (az 180)'],['Four roof gables simplified hip+dormers', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 316m2/23x26m vs nomination 35x55ft (10.7x16.8m,179m2) house; merges adjacent mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
