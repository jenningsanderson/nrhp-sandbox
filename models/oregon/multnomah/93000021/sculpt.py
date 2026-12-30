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
 {'gersId':'a642bd55-152c-4c07-bd34-667d8854df8c','version':2,
  'outline':[[-122.7074431,45.534753],[-122.7074434,45.5347923],[-122.7074231,45.5348074],[-122.707424,45.5348333],[-122.7074447,45.5348458],[-122.7074463,45.5348813],[-122.7074783,45.5348805],[-122.7074789,45.5349474],[-122.7075706,45.5349428],[-122.7075689,45.5348695],[-122.7075313,45.5348706],[-122.7075301,45.5348399],[-122.7075709,45.5348391],[-122.7075672,45.5347911],[-122.7075416,45.5347916],[-122.7075383,45.5347521],[-122.7074988,45.5347512],[-122.7074912,45.5347424],[-122.7074655,45.5347425],[-122.7074539,45.5347527],[-122.7074431,45.534753]]},
]
footprints.use(FOOTPRINTS, name='Hamilton, Alexander B. and Anna Balch, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='93000021'
# Hamilton, Alexander B. and Anna Balch, House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st High Victorian Italianate shiplap, flat roof bracketed cornice, slant bays front/side basement-2nd, encircling porch S/W + balcony; photo bays porch balcony
b=B(REF,wall=(0.72, 0.66, 0.56),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=7.0; TOTAL=7.7; FLOORS=3
FRONT=front_edge(b,180)  # principal facade azimuth ~180deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
band(b,EAVE-0.38,EAVE,'trim',0.16)
# Independent review fix (separate reviewer, did not sculpt): slant bays front/side (Sec7/photo) were entirely missing; front and side slant bays, encircling porch posts/balcony and bracketed cornice added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
bay_front(b,FRONT,3,EAVE,side=0.72,size=3.2); bay_front(b,front_edge(b,90),3,EAVE,side=0.5,size=3.0)
for _t in (0.14,0.32,0.5):
 _x,_y=_fp(_t,1.95); b.box('trim',_x,_y,0,5.9,0.22,0.22)
band(b,EAVE-0.6,EAVE-0.25,'trim',0.22)
AZ=(180-180-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st High Victorian Italianate shiplap, flat roof bracketed cornice, slant bays front/side basement-2nd, encircling porch S/W + balcony; photo bays porch balcony','Queue footprint 180m2 height 5.236147403717041 score 56.7 front azimuth ~180'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
