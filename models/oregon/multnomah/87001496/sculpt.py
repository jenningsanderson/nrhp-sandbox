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
 {'gersId':'8a5526fb-ee08-46ef-a641-64aeb65d4cd8','version':1,
  'outline':[[-122.6996913,45.5214315],[-122.6996909,45.5215865],[-122.6997018,45.5215865],[-122.6997017,45.5216129],[-122.6997797,45.521613],[-122.6997797,45.5215853],[-122.6998075,45.5215853],[-122.6998074,45.5216291],[-122.6998652,45.5216292],[-122.6998657,45.5214317],[-122.6996913,45.5214315]]},
]
footprints.use(FOOTPRINTS, name='Schnabel, Charles J. and Elsa, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2
from _oregon_finish import finish
REF='87001496'; AZ=235
# Schnabel, Charles J. and Elsa, House, Portland — bespoke manual sculpt, tranche20
# Evidence read/viewed: Nomination: Arts&Crafts 2.5st 4500sqft faces south SW Park Place, steep 45deg roof faces north/south, shed dormers front/rear enormous 2nd dormer 3 windows, red brick veneer basement, beveled wood shingles upper, stucco half-timber peaks/dormers, enclosed front porch multi-pane + front bay, 8-over-1 sash; photos south front twin gables/dormers shingles awnings
b=B(REF,wall=(0.68, 0.58, 0.47),roof=(0.36, 0.32, 0.29),trim=(0.9, 0.86, 0.78),accent=(0.42, 0.34, 0.27))
EAVE=7.2; TOTAL=11.4; FRONT=9  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/basement plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[1.000,-0.002])  # footprint-following gable, ridge parallel front
openings(b,FRONT,2,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.55)
dormers_front(b,FRONT,2,EAVE,TOTAL)
# half-timbering: dark accent studs/rails on front upper story (Tudor evidence)
band(b,3.96,4.24,'accent',0.14)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in [i/9 for i in range(1,9)]:
 x=a[0]+(c[0]-a[0])*t+n[0]*0.12; y=a[1]+(c[1]-a[1])*t+n[1]*0.12; b.box('accent',x,y,3.96,EAVE,0.22,0.12,yaw=yaw)
porch_front(b,FRONT,width_frac=0.55,depth=1.9,h=2.75,cols=4)
bay_front(b,FRONT,2,EAVE,side=0.74,size=2.7)
chimneys(b,2,TOTAL+0.55)
awning_front(b,FRONT)
# Independent review fix (separate reviewer, did not sculpt): enormous shed dormer with three windows on front slope (Sec7/photo) was two small dormers; wide shed dormer added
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
_x,_y=_front_pt(0.5,-1.7); b.box('wall',_x,_y,EAVE+0.4,EAVE+2.5,6.2,2.2,yaw=_yaw); b.box('glass',_x+_n[0]*1.14,_y+_n[1]*1.14,EAVE+0.9,EAVE+2.1,4.8,0.12,yaw=_yaw); b.box('roof',_x,_y,EAVE+2.5,EAVE+2.85,6.7,2.7,yaw=_yaw)
AZ=325  # render3 azimuth: principal front elevation (render2 azimuth showed rear/side)

finish(b,EAVE,TOTAL,['Nomination: Arts&Crafts 2.5st 4500sqft faces south SW Park Place, steep 45deg roof faces north/south, shed dormers front/rear enormous 2nd dormer 3 windows, red brick veneer basement, beveled wood shingles upper, stucco half-timber peaks/dormers, enclosed front porch multi-pane + front bay, 8-over-1 sash; photos south front twin gables/dormers shingles awnings', 'Queue footprint 273m2 height 9.3 score 72.3 front edge 9 (az 180)'],['Dormer scale simplified', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
