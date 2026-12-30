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
 {'gersId':'40905229-df32-43c3-80bb-3e9f4f47f07e','version':2,
  'outline':[[-123.2850371,44.5709133],[-123.2850007,44.5709133],[-123.2850006,44.5708639],[-123.2849575,44.570864],[-123.2849575,44.5708782],[-123.284834,44.5708783],[-123.2848341,44.5709258],[-123.284882,44.5709257],[-123.284882,44.5709679],[-123.285065,44.5709678],[-123.2850649,44.5709133],[-123.2850371,44.5709133]]},
]
footprints.use(FOOTPRINTS, name='Bexell, John, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='92000064'; AZ=55
# Bexell, John, House, Corvallis — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Tudor Revival Norman Farmhouse single-story block very steep 16/12 gable roof N-S ridge, comb-sawn cedar shingles (paint changed light green to dark red), stucco+false half-timbering gable ends/dormers, complex wall dormers each slope, large central combed-brick chimney, shed wing east; photos steep front gable half-timbered, arched entry
b=B(REF,wall=(0.52, 0.26, 0.22),roof=(0.3, 0.28, 0.27),trim=(0.9, 0.86, 0.78),accent=(0.3, 0.22, 0.16))
EAVE=3.2; TOTAL=8.2; FRONT=8  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[-0.001,1.000])  # footprint-following gable, ridge perpendicular front (front gable)
openings(b,FRONT,1,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
# half-timbering: dark accent studs/rails on front upper story (Tudor evidence)
band(b,1.76,2.04,'accent',0.14)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in [i/9 for i in range(1,9)]:
 x=a[0]+(c[0]-a[0])*t+n[0]*0.12; y=a[1]+(c[1]-a[1])*t+n[1]*0.12; b.box('accent',x,y,1.76,EAVE,0.22,0.12,yaw=yaw)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL+0.55)
# arched entry, no porch (Sec7/photo)
# Independent review fix (separate reviewer, did not sculpt): no front porch in Sec7/photo (arched entry in steep gable); porch removed, arched entry and large central combed-brick chimney added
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
_arch(b,FRONT,t=0.5,w=2.2,h0=0.1,h1=3.1)
b.box('brick',b.cx,b.cy,TOTAL-2.4,TOTAL+1.1,1.5,1.1)
AZ=145  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Tudor Revival Norman Farmhouse single-story block very steep 16/12 gable roof N-S ridge, comb-sawn cedar shingles (paint changed light green to dark red), stucco+false half-timbering gable ends/dormers, complex wall dormers each slope, large central combed-brick chimney, shed wing east; photos steep front gable half-timbered, arched entry', 'Queue footprint 150m2 height 5.0629048347473145 score 72.7 front edge 8 (az 0)'],['Catslide eave curve not modelled; dormer system simplified', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
