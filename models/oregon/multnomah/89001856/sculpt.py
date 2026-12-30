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
 {'gersId':'4f24d282-644b-49c4-8c8b-5dc2965cdcb9','version':1,
  'outline':[[-122.6271768,45.5199623],[-122.6270261,45.5199618],[-122.6270263,45.5199355],[-122.6269668,45.5199353],[-122.6269659,45.52007],[-122.627176,45.5200707],[-122.6271768,45.5199623]]},
]
footprints.use(FOOTPRINTS, name='Bader, Louis J., House and Garden')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='89001856'; AZ=55
# Bader, Louis J., House and Garden, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Tudor Revival 2.5st stucco decorative half-timbers, faces north Oak St, main wing 43.5x31ft+11ft west extension, rear SE wing, main roof hipped centred above entry porch, front gable NW elaborately half-timbered, massive brick chimney west above ridge; photos north front half-timber gable+chimney+hip roof
b=B(REF,wall=(0.86, 0.82, 0.72),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.34, 0.25, 0.18))
EAVE=7.0; TOTAL=9.7; FRONT=4  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-1.000,0.005])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
# half-timbering: dark accent studs/rails on front upper story (Tudor evidence)
band(b,3.85,4.13,'accent',0.14)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in [i/9 for i in range(1,9)]:
 x=a[0]+(c[0]-a[0])*t+n[0]*0.12; y=a[1]+(c[1]-a[1])*t+n[1]*0.12; b.box('accent',x,y,3.85,EAVE,0.22,0.12,yaw=yaw)
porch_front(b,FRONT,width_frac=0.34,depth=1.9,h=2.75,cols=4)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): elaborately half-timbered front gable at NW corner (Sec7/photo) was missing; gablet added at west end of north front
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
_gablet(b,FRONT,t=0.18,w=3.4,h0=3.6,h=TOTAL-0.2)
AZ=145  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Tudor Revival 2.5st stucco decorative half-timbers, faces north Oak St, main wing 43.5x31ft+11ft west extension, rear SE wing, main roof hipped centred above entry porch, front gable NW elaborately half-timbered, massive brick chimney west above ridge; photos north front half-timber gable+chimney+hip roof', 'Queue footprint 211m2 height 9.7 score 72.5 front edge 4 (az 0)'],['Intersecting hip gables simplified', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
