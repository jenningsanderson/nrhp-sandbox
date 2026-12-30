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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'99e8e6b9-c283-4dda-8023-f5c2933301f2','version':4,
  'outline':[[-121.5670439,45.5390137],[-121.5670452,45.5389544],[-121.5668077,45.538952],[-121.5668059,45.5390357],[-121.5667764,45.5390354],[-121.5667702,45.5393303],[-121.5669246,45.5393319],[-121.5669286,45.5391403],[-121.5670439,45.5391415],[-121.5670451,45.5390841],[-121.5670719,45.5390844],[-121.5670734,45.539014],[-121.5670439,45.5390137]]},
]
footprints.use(FOOTPRINTS, name='Mt. Hood School House')
from _t10_helpers import *
from _oregon_finish import finish
REF='87000680'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st+basement frame school weatherboard,hip roof,W gable porch,square shingle belfry flared base hip cap,1925 gymnasium wing in T footprint,photo W+side
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.62, 0.62, 0.6),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.6; TOTAL=11.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,8.8,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.6,w=1.3,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.42,2.2,3.2,4)
prism(b,b.cx,b.cy+6,1.6,6.4,9.2,'wall',n=4)
cone(b,b.cx,b.cy+6,2.0,9.2,11.0,'roof',n=4)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): square shingle belfry with hip cap repositioned/enlarged over W porch slope and porch widened per W photo/Sec7; TOTAL corrected 8.2->11.0 for belfry
prism(b,b.cx,b.cy,1.8,6.6,9.4,'wall',n=4)
cone(b,b.cx,b.cy,2.3,9.4,11.0,'roof',n=4)
porch_front(b,FRONT,0.55,2.6,3.5,4)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st+basement frame school weatherboard,hip roof,W gable porch,square shingle belfry flared base hip cap,1925 gymnasium wing in T footprint,photo W+side','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
