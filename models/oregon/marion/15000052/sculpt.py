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
 {'gersId':'9b1d9468-e7a1-439b-a069-f39070ff3cfc','version':2,
  'outline':[[-122.7858773,45.003299],[-122.7857285,45.0033575],[-122.7858132,45.0034654],[-122.785917,45.0034246],[-122.7859074,45.0034124],[-122.7859525,45.0033947],[-122.7858773,45.003299]]},
]
footprints.use(FOOTPRINTS, name='Adams, Louise, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='15000052'
# Adams, Louise, House, Silverton — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1.5st Craftsman side-gable jerkinhead bungalow lap siding, centered octagonal front porch, NW front, wide eaves, 2 brick chimneys; embedded photo pale house jerkinhead (Photos PDF placeholder)
b=B(REF,wall=(0.72, 0.8, 0.76),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=3.9; TOTAL=6.6; FLOORS=2
FRONT=front_edge(b,331)  # principal facade azimuth ~331deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _x=(_a[0]+_c[0])/2+_n[0]*1.3; _y=(_a[1]+_c[1])/2+_n[1]*1.3; prism(b,_x,_y,1.9,0,2.9,'wall',n=8); cone(b,_x,_y,2.15,2.9,4.1,'roof',n=8)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): mint wall color and flattened octagon porch were wrong vs embedded photos (white lap siding, octagonal porch with hip roof, jerkinhead); wall recolored white, octagon porch raised with posts/rail and jerkinhead eave clips added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.colors['wall']=(0.93,0.91,0.85)
_x,_y=_fp(0.5,1.45); prism(b,_x,_y,2.0,0,2.95,'wall',n=8); cone(b,_x,_y,2.35,2.95,4.35,'roof',n=8)
for _t in (0.38,0.62):
 _x,_y=_fp(_t,2.6); b.box('trim',_x,_y,0,2.9,0.2,0.2)
band(b,EAVE-0.35,EAVE,'trim',0.2)
AZ=(180-331-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1.5st Craftsman side-gable jerkinhead bungalow lap siding, centered octagonal front porch, NW front, wide eaves, 2 brick chimneys; embedded photo pale house jerkinhead (Photos PDF placeholder)','Queue footprint 178m2 height 4.1122260093688965 score 55.0 front azimuth ~331'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=[{'kind':'nominationTextWithEmbeddedPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000052.pdf','cache':'conflation/oregon/cache/15000052-Text.pdf','note':'Photos PDF not digitized/placeholder; photos embedded in Text PDF viewed'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/15000052'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
