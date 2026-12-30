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
 {'gersId':'9c3c3833-ccae-4af2-af6d-0c66046ca048','version':1,
  'outline':[[-122.936878,45.5549699],[-122.936878,45.5550399],[-122.9368861,45.5550399],[-122.936898,45.5550399],[-122.936898,45.5550861],[-122.93696,45.555086],[-122.937052,45.5551452],[-122.937168,45.5550567],[-122.937085,45.5550029],[-122.937085,45.5549697],[-122.936878,45.5549699]]},
]
footprints.use(FOOTPRINTS, name='Shute-Meierjurgen Farmstead')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='100002647'
# Shute-Meierjurgen Farmstead, Hillsboro — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Queen Anne-vernacular farmhouse cross-gable, double-drop weatherboard, shingle gables, full-width double porch columns/turned posts, north wing; embedded photos white house green gable (Photos PDF not digitized)
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.9, 0.84),accent=(0.25, 0.4, 0.32))
EAVE=6.8; TOTAL=9.6; FLOORS=2
FRONT=front_edge(b,180)  # principal facade azimuth ~180deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
gablet(b,FRONT,0.50,2.4,EAVE*0.55,TOTAL)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): full-width double porch read as slab with green balcony blocks; turned porch posts, upper balustrade and green shingle front gable added per Sec7/embedded photos
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.12,0.3,0.5,0.7,0.88):
 _x,_y=_fp(_t,2.0); b.box('trim',_x,_y,0,6.1,0.22,0.22)
_x,_y=_fp(0.5,2.02); b.box('trim',_x,_y,3.8,4.65,_L*0.74,0.09,yaw=_yaw)
gablet(b,FRONT,0.5,3.4,EAVE*0.45,TOTAL+0.25)
AZ=(180-180-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Queen Anne-vernacular farmhouse cross-gable, double-drop weatherboard, shingle gables, full-width double porch columns/turned posts, north wing; embedded photos white house green gable (Photos PDF not digitized)','Queue footprint 280m2 height 8.2 score 61.7 front azimuth ~180'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=[{'kind':'nominationTextWithEmbeddedPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002647.pdf','cache':'conflation/oregon/cache/100002647-Text.pdf','note':'Photos PDF not digitized/placeholder; photos embedded in Text PDF viewed'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/100002647'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
