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
 {'gersId':'eff4b350-d6d1-4c37-a9ae-bbd99a3e3372','version':2,
  'outline':[[-121.77487,42.228523],[-121.774519,42.228639],[-121.774591,42.228759],[-121.77462,42.228757],[-121.774623,42.228783],[-121.77456,42.228824],[-121.774618,42.22892],[-121.774716,42.228888],[-121.774754,42.228951],[-121.774721,42.228961],[-121.774724,42.22898],[-121.77474,42.228979],[-121.774763,42.228972],[-121.774807,42.229042],[-121.774973,42.228988],[-121.775024,42.229074],[-121.775093,42.229069],[-121.77516,42.229047],[-121.775156,42.229017],[-121.775174,42.229011],[-121.775128,42.228934],[-121.775177,42.228918],[-121.775166,42.228828],[-121.775102,42.228721],[-121.775158,42.228702],[-121.775092,42.228594],[-121.775007,42.228599],[-121.774972,42.228541],[-121.774884,42.228547],[-121.77487,42.228523]]},
]
footprints.use(FOOTPRINTS, name='Klamath County Armory & Auditorium')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='11000295'
# Klamath County Armory & Auditorium, Klamath Falls — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Art Deco armory multi-color rough brick, vaulted drill-hall roof + flat roofs, tall windows engaged columns cast-stone pilasters, faces SW; embedded photos brick armory + vaulted hall (Photos PDF not digitized, photos in Text PDF)
b=B(REF,wall=(0.58, 0.42, 0.34),roof=(0.45, 0.42, 0.4),trim=(0.62, 0.58, 0.52),accent=(0.3, 0.26, 0.22))
EAVE=8.0; TOTAL=12.5; FLOORS=2
FRONT=front_edge(b,156)  # principal facade azimuth ~156deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)  # render1 barrel sail overhung footprint; vault approximated by hip mass
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.0,arch=True,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
band(b,EAVE-0.38,EAVE,'trim',0.16)
# Independent review fix (separate reviewer, did not sculpt): vaulted drill-hall roof was approximated by a hip slab and tall windows/pilasters missing; barrel vault over central hall, engaged pilasters and tall window strips added per Sec7/embedded photos
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
hip_prism(b,b.cx,b.cy,34,22,EAVE+0.2,TOTAL+0.8,yaw=_yaw)  # inset vaulted drill-hall mass (barrel bbox sail rejected in render3 check)
for _t in (0.12,0.3,0.5,0.7,0.88):
 _x,_y=_fp(_t,0.32); b.box('trim',_x,_y,0.4,EAVE-0.2,0.8,0.4,yaw=_yaw); b.box('glass',_x+_n[0]*0.24,_y+_n[1]*0.24,1.0,EAVE-1.0,1.15,0.12,yaw=_yaw)
AZ=(180-156-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Art Deco armory multi-color rough brick, vaulted drill-hall roof + flat roofs, tall windows engaged columns cast-stone pilasters, faces SW; embedded photos brick armory + vaulted hall (Photos PDF not digitized, photos in Text PDF)','Queue footprint 2204m2 height 7.130392551422119 score 63.0 front azimuth ~156'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=[{'kind':'nominationTextWithEmbeddedPhotos','url':'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000295.pdf','cache':'conflation/oregon/cache/11000295-Text.pdf','note':'Photos PDF not digitized/placeholder; photos embedded in Text PDF viewed'},{'kind':'nrhpAsset','url':'https://npgallery.nps.gov/AssetDetail/NRIS/11000295'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
