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
 {'gersId':'9d042ae5-dce8-49e0-9b3e-2052370b2b4a','version':2,
  'outline':[[-123.8055165,46.1907341],[-123.8055877,46.1907343],[-123.8055885,46.190631],[-123.8054468,46.1906305],[-123.8054468,46.1906408],[-123.805378,46.1906405],[-123.8053774,46.1907204],[-123.8054439,46.1907206],[-123.8054436,46.1907542],[-123.8055163,46.1907544],[-123.8055165,46.1907341]]},
]
footprints.use(FOOTPRINTS, name='Holmes, Gustavus, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='84000121'; AZ=325
# Holmes, Gustavus, House, Astoria — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Queen Anne/Eastlake massive, oriented west, balloon frame varied horizontal/vertical/diagonal wood sheathing, belt courses, projecting bays/towers, square tower NW corner at 45deg elongated hipped roof complementing main hip+gables composition shingle, slanted oriel SW tented roof, west gable above porch, 2 tall chimneys; photos NW/SW tower+bays+porch
b=B(REF,wall=(0.86, 0.83, 0.74),roof=(0.3, 0.29, 0.28),trim=(0.94, 0.92, 0.86),accent=(0.5, 0.44, 0.36))
EAVE=7.0; TOTAL=10.8; FRONT=1  # front edge outward azimuth ~270deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=True,axis=[-0.005,-1.000])  # footprint-following hip (render1 bbox slab overhung irregular plan; fixed)
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
tower_corner(b,FRONT,side=1,size=3.4,h=9.8,roof_h=2.4,octagon=False)
porch_front(b,FRONT,width_frac=0.5,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
band(b,3.64,3.96,'trim',0.13)  # belt course between stories
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): slanted oriel bay with tented roof on SW corner (Sec7/photo) was missing; oriel added opposite NW square tower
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
_x,_y=_front_pt(0.06,0.7); prism(b,_x,_y,1.35,2.6,6.4,'wall',n=6); cone(b,_x,_y,1.65,6.4,8.3,'roof',n=6)
AZ=235  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Queen Anne/Eastlake massive, oriented west, balloon frame varied horizontal/vertical/diagonal wood sheathing, belt courses, projecting bays/towers, square tower NW corner at 45deg elongated hipped roof complementing main hip+gables composition shingle, slanted oriel SW tented roof, west gable above porch, 2 tall chimneys; photos NW/SW tower+bays+porch', 'Queue footprint 186m2 height 5.631466388702393 score 72.5 front edge 1 (az 270)'],['Tower angle approximated axis-aligned corner', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
