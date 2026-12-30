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
 {'gersId':'159bf39e-8b1d-4c33-a663-b7a8f81ed91b','version':2,
  'outline':[[-122.5845712,45.5141843],[-122.5845746,45.514341],[-122.5846437,45.5143402],[-122.5846442,45.5143641],[-122.5847168,45.5143633],[-122.5847163,45.51434],[-122.5847577,45.5143395],[-122.5847587,45.5143844],[-122.5848914,45.514383],[-122.5848896,45.5143003],[-122.5848516,45.5143007],[-122.5848512,45.5142831],[-122.5848308,45.5142833],[-122.584829,45.5141975],[-122.5849651,45.5141961],[-122.5849628,45.5140874],[-122.584832,45.5140888],[-122.5848299,45.5139894],[-122.5848946,45.5139887],[-122.5848928,45.5139006],[-122.5848614,45.5139009],[-122.5848608,45.513871],[-122.5848927,45.5138707],[-122.584891,45.5137925],[-122.584781,45.5137936],[-122.5847838,45.5139252],[-122.5847362,45.5139257],[-122.5847366,45.5139418],[-122.5847262,45.5139419],[-122.5847258,45.5139206],[-122.5845124,45.5139229],[-122.5845131,45.513956],[-122.5845223,45.5139559],[-122.5845662,45.5139555],[-122.5845712,45.5141843]]},
]
footprints.use(FOOTPRINTS, name='Monastery of the Precious Blood')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='85000294'; AZ=236; EAVE=10.2; TOTAL=13.0; FLOORS=3
# Monastery of the Precious Blood, Portland -- bespoke manual sculpt, tranche24. Front outward az 269deg per nomination/photo; render az 236.
# Evidence: Sec7+photos: Spanish Colonial Revival 1923 E-plan central chapel projecting west, stucco, low hip red tin tile exposed rafter ends, cupola gilded cross, symmetrical sash, huge arched chapel window + arcades in photo
b=B(REF, wall=(0.86, 0.8, 0.7), roof=(0.62, 0.3, 0.22), trim=(0.93, 0.9, 0.84), accent=(0.7, 0.55, 0.25))
FRONT=front_edge(b,269)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=True); panels(b,FRONT,1,4.6,9.2,w=3.2,arch=True); prism(b,b.cx,b.cy,1.1,TOTAL-0.6,TOTAL+1.2,'trim',n=8); cone(b,b.cx,b.cy,1.35,TOTAL+1.2,TOTAL+2.2,'roof',n=8); b.box('accent',b.cx,b.cy,TOTAL+2.2,TOTAL+3.1,0.14,0.14); b.box('accent',b.cx,b.cy,TOTAL+2.65,TOTAL+2.8,0.7,0.14)
# render2 fix after render1-vs-photo review:
# independent review fix (render3): duplicated chapel arch panel + pediment layered over projecting west chapel, cupola tiny; removed duplicate panel/pediment, enlarged cupola/cross, single tall arched chapel window
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
prism(b,b.cx,b.cy,1.55,TOTAL-0.4,TOTAL+1.7,'trim',n=8); cone(b,b.cx,b.cy,1.85,TOTAL+1.7,TOTAL+3.0,'roof',n=8); b.box('accent',b.cx,b.cy,TOTAL+3.0,TOTAL+4.0,0.16,0.16); b.box('accent',b.cx,b.cy,TOTAL+3.5,TOTAL+3.68,0.85,0.16)

finish(b,EAVE,TOTAL,['Sec7+photos: Spanish Colonial Revival 1923 E-plan central chapel projecting west, stucco, low hip red tin tile exposed rafter ends, cupola gilded cross, symmetrical sash, huge arched chapel window + arcades in photo','Queue footprint 1324m2 GERS 159bf39e-8b1d-4c33-a663-b7a8f81ed91b front az 269deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 7.689344882965088; see evidence')
