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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='90000684'; AZ=235
# Livesley, T. A., House, Salem — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination Sec7: Tudor 2.5st+daylight basement, light-tan stucco + brown half-timbering, high hipped wood-shingle roofs with hipped dormers, multipane casements, U-shaped front facing south, jetty/belt course; photo historic view shows half-timbered upper story, steep hip roofs, dormers
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.38, 0.32, 0.26),trim=(0.9, 0.86, 0.76),accent=(0.32, 0.22, 0.15))
EAVE=7.6; TOTAL=11.0; FRONT=23  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[0.999,-0.040])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,3,EAVE,spacing=3.4,w=0.95,arch=False,storefront=False,win_h=1.55)
# half-timbering: dark accent studs/rails on front upper story (Tudor evidence)
band(b,4.18,4.46,'accent',0.14)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in [i/9 for i in range(1,9)]:
 x=a[0]+(c[0]-a[0])*t+n[0]*0.12; y=a[1]+(c[1]-a[1])*t+n[1]*0.12; b.box('accent',x,y,4.18,EAVE,0.22,0.12,yaw=yaw)
dormers_front(b,FRONT,4,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.55)
bay_front(b,FRONT,3,EAVE,side=0.74,size=2.7)
# Independent review fix (separate reviewer, did not sculpt): oval breakfast-room tower with conical roof (Sec7/photo) was missing; added tower on south front, render azimuth corrected to front elevation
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
_x,_y=_front_pt(0.38,0.4); prism(b,_x,_y,1.7,0,EAVE,'wall',n=12); cone(b,_x,_y,1.95,EAVE,TOTAL+0.7,'roof',n=12)
AZ=323  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination Sec7: Tudor 2.5st+daylight basement, light-tan stucco + brown half-timbering, high hipped wood-shingle roofs with hipped dormers, multipane casements, U-shaped front facing south, jetty/belt course; photo historic view shows half-timbered upper story, steep hip roofs, dormers', 'Queue footprint 424m2 height 7.667664051055908 score 73.2 front edge 23 (az 180)'],['Irregular U-plan blocks simplified to footprint walls + single hip mass; half-timber pattern schematic', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
