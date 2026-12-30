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
 {'gersId':'d05bca16-8fe1-459f-a050-865e4fcd2b87','version':1,
  'outline':[[-122.6538996,45.5097311],[-122.6539001,45.5097968],[-122.6540367,45.5097982],[-122.6540381,45.5097314],[-122.6538996,45.5097311]]},
]
footprints.use(FOOTPRINTS, name='Bartman, Gustave, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='89000098'
# Bartman, Gustave, House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st cross-gable, bevelled shiplap, diamond/hex shingles in gables, east facade 2st polygonal bay + double porch, 2 corbelled chimneys, brick foundation; photo tall narrow house double porch bay
b=B(REF,wall=(0.8, 0.76, 0.66),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.4; TOTAL=9.2; FLOORS=3
FRONT=front_edge(b,90)  # principal facade azimuth ~90deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=2.8,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.8)
chimneys(b,2,TOTAL+0.55)
gablet(b,FRONT,0.5,3.0,EAVE*0.62,TOTAL)  # render1 front gable read as pyramid; add documented front gable
# Independent review fix (separate reviewer, did not sculpt): polygonal bay was a blank glass slab and double porch lacked posts/balustrade; bay window mullions, chamfered porch posts with brackets and upper balustrade added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _s in range(2):
 _x,_y=_fp(0.72,1.25); b.box('trim',_x,_y,_s*3.2+0.8,_s*3.2+2.6,0.16,0.14,yaw=_yaw)
for _t in (0.12,0.32,0.52):
 _x,_y=_fp(_t,1.95); b.box('trim',_x,_y,0,5.9,0.22,0.22)
_x,_y=_fp(0.32,1.95); b.box('trim',_x,_y,3.75,4.55,3.4,0.09,yaw=_yaw)
AZ=(180-90-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st cross-gable, bevelled shiplap, diamond/hex shingles in gables, east facade 2st polygonal bay + double porch, 2 corbelled chimneys, brick foundation; photo tall narrow house double porch bay','Queue footprint 79m2 height 7.6 score 65.5 front azimuth ~90'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
