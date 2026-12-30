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
 {'gersId':'faed6184-623f-422d-95b9-18e2cc5929ba','version':3,
  'outline':[[-117.4323185,45.4881681],[-117.4323198,45.4882948],[-117.4325746,45.4882935],[-117.432575,45.4883323],[-117.4326206,45.4883321],[-117.4326204,45.4883121],[-117.4327491,45.4883114],[-117.4327483,45.4882362],[-117.4326142,45.4882369],[-117.4326144,45.4882531],[-117.4325581,45.4882534],[-117.4325572,45.4881669],[-117.4323185,45.4881681]]},
]
footprints.use(FOOTPRINTS, name='Lostine Pharmacy')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='14000961'
# Lostine Pharmacy, Lostine — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Bowlby stone rusticated two-part commercial, flat roof stepped stone parapet, wood storefront, segmental stone arches, 1st office wing; embedded photo stone storefront (Photos PDF placeholder)
b=B(REF,wall=(0.62, 0.58, 0.52),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=7.4; TOTAL=8.1; FLOORS=2
FRONT=front_edge(b,90)  # principal facade azimuth ~90deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=True,storefront=True,win_h=min(1.55,EAVE/FLOORS*0.55))
band(b,EAVE-0.38,EAVE,'trim',0.16)
# Independent review fix (separate reviewer, did not sculpt): stepped stone parapet and one-story office wing were missing (render2 uniform block); stepped parapet, segmental stone arches and lower office-wing roofline added per Sec7/embedded photos
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.32,0.28); b.box('wall',_x,_y,EAVE-0.2,EAVE+0.85,_L*0.42,0.4,yaw=_yaw); b.box('wall',_x,_y,EAVE+0.85,EAVE+1.45,_L*0.24,0.4,yaw=_yaw)
_x,_y=_fp(0.82,0.28); b.box('wall',_x,_y,3.55,4.35,_L*0.3,0.4,yaw=_yaw)
for _t in (0.2,0.44):
 _x,_y=_fp(_t,0.36); b.box('trim',_x,_y,5.85,6.35,1.9,0.16,yaw=_yaw)
AZ=(180-90-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Bowlby stone rusticated two-part commercial, flat roof stepped stone parapet, wood storefront, segmental stone arches, 1st office wing; embedded photo stone storefront (Photos PDF placeholder)','Queue footprint 386m2 height 5.188592433929443 score 60.0 front azimuth ~90'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=[{'kind':'nominationTextWithEmbeddedPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000961.pdf','cache':'conflation/oregon/cache/14000961-Text.pdf','note':'Photos PDF not digitized/placeholder; photos embedded in Text PDF viewed'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/14000961'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
