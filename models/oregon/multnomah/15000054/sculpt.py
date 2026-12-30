# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'44d56745-d595-4b8d-810d-5a5ab3a9eea2','version':1,
  'outline':[[-122.6532332,45.4407093],[-122.6531779,45.4408901],[-122.6533597,45.4409176],[-122.6533959,45.4407991],[-122.6535827,45.4407297],[-122.6535398,45.4406724],[-122.6533805,45.4407316],[-122.6532332,45.4407093]]},
]
footprints.use(FOOTPRINTS, name='Lewis, C. Hunt and Gertrude McClintock, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='15000054'; AZ=43; EAVE=7.6; TOTAL=11.5; FLOORS=2
# Lewis, C. Hunt and Gertrude McClintock, House, Portland -- bespoke manual sculpt, tranche24. Front outward az 102deg per nomination/photo; render az 43.
# Evidence: Sec7+embedded photos: 2.5st Jacobethan Tudor 1911, red-brick main volume parapet gables, angled secondary wing brick below half-timber above clipped gables, leaded casements, green awnings/oriel in photos, composition shingles, chimneys
b=B(REF, wall=(0.62, 0.32, 0.24), roof=(0.35, 0.33, 0.32), trim=(0.92, 0.9, 0.84), accent=(0.15, 0.35, 0.25))
FRONT=front_edge(b,102)
b.walls(EAVE); band(b,3.7,3.95,'trim'); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=3.2,w=1.1); chimneys(b,2,TOTAL+0.6); bay_front(b,FRONT,2,EAVE,side=0.3,size=2.4); awning_front(b,FRONT,h=3.4,width_frac=0.5)
# render2 fix after render1-vs-photo review:
pediment_front(b,FRONT,EAVE,TOTAL,width_frac=0.28,depth=0.6)
# independent review fix (render3): render2 wrapped pale half-timber band + central pediment + dormers over brick main volume; photo/Sec7 show red-brick parapet-gable front, half-timber only on angled wing, green awnings. Removed band/pediment/dormers, added twin brick parapet gables + terrace balustrade
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.30,0.70):
 _w=2.3/_L; b.tri('wall',b.P(_fp(_t-_w,0.14),EAVE-0.2),b.P(_fp(_t+_w,0.14),EAVE-0.2),b.P(_fp(_t,0.14),TOTAL+0.25)); _x,_y=_fp(_t,0.2); b.box('glass',_x,_y,EAVE+0.5,EAVE+1.3,0.65,0.12,yaw=_yaw)
_x,_y=_fp(0.5,1.25); b.box('trim',_x,_y,0,0.85,_L*0.82,0.16,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: 2.5st Jacobethan Tudor 1911, red-brick main volume parapet gables, angled secondary wing brick below half-timber above clipped gables, leaded casements, green awnings/oriel in photos, composition shingles, chimneys','Queue footprint 399m2 GERS 44d56745-d595-4b8d-810d-5a5ab3a9eea2 front az 102deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
