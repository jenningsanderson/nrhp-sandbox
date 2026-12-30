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
 {'gersId':'1a94c2ff-79c8-42a2-b9a6-e6cb68dd8d61','version':1,
  'outline':[[-122.6073463,45.364281],[-122.6072764,45.3642273],[-122.6072329,45.3642553],[-122.6072495,45.3642681],[-122.6071454,45.3643351],[-122.6071328,45.3643253],[-122.6070748,45.3643626],[-122.6071425,45.3644145],[-122.6071928,45.3643821],[-122.6072218,45.3644043],[-122.6073387,45.3643292],[-122.6073081,45.3643056],[-122.6073463,45.364281]]},
]
footprints.use(FOOTPRINTS, name='McLean, Dr. Edward and Anne, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100011430'; AZ=35
# McLean, Dr. Edward and Anne, House, West Linn — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO Colonial Revival symmetrical side gable rolled thatch multilight portico sunroom garage wings colour inferred
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.45, 0.38, 0.3),trim=(0.94, 0.91, 0.85),accent=(0.4, 0.32, 0.25))
EAVE=7.2; TOTAL=9.8; FRONT=9  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,2,1,2.9,w=1.1,arch=False,door_at=None)  # edge 0 L=8.1m floor0
panels(b,0,2,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 0 L=8.1m floor1
panels(b,1,1,1,2.9,w=1.1,arch=False,door_at=None)  # edge 1 L=4.6m floor0
panels(b,1,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 1 L=4.6m floor1
panels(b,3,3,1,2.9,w=1.1,arch=False,door_at=None)  # edge 3 L=11.0m floor0
panels(b,3,3,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 3 L=11.0m floor1
panels(b,5,2,1,2.9,w=1.1,arch=False,door_at=None)  # edge 5 L=6.1m floor0
panels(b,5,2,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 5 L=6.1m floor1
panels(b,6,2,1,2.9,w=1.1,arch=False,door_at=None)  # edge 6 L=7.8m floor0
panels(b,6,2,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 6 L=7.8m floor1
panels(b,7,1,1,2.9,w=1.1,arch=False,door_at=None)  # edge 7 L=5.3m floor0
panels(b,7,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 7 L=5.3m floor1
panels(b,8,1,1,2.9,w=1.1,arch=False,door_at=None)  # edge 8 L=3.3m floor0
panels(b,8,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 8 L=3.3m floor1
panels(b,9,3,1,2.9,w=1.1,arch=False,door_at=1)  # edge 9 L=12.3m floor0
panels(b,9,3,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 9 L=12.3m floor1
panels(b,10,1,1,2.9,w=1.1,arch=False,door_at=None)  # edge 10 L=3.5m floor0
panels(b,10,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 10 L=3.5m floor1
panels(b,11,1,1,2.9,w=1.1,arch=False,door_at=None)  # edge 11 L=4.0m floor0
panels(b,11,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 11 L=4.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.62,h=3.4,depth=2.6)
for k in range(4):
 t=0.24+0.52*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*2.45; y=a[1]+(c[1]-a[1])*t+n[1]*2.45; b.box('trim',x,y,0,3.4,0.42,0.42)
band(b,3.4,3.95,'trim',0.05)  # entablature (approx, front-weighted in render)
for _dx,_dy in [(-3, 0), (3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO Colonial Revival symmetrical side gable rolled thatch multilight portico sunroom garage wings colour inferred', 'Queue footprint 197m2 height 6.140594959259033 floors 3 score 140.0 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://apps.oregon.gov/oregon-newsroom/OR/OPRD/Posts/Post/National-Park-Service-Lists-Dr-Edward-and-Anne-McLean-House-in-West-Linn-Clackamas-County-in-the-National-Register-of-Historic-Places']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011430.pdf', 'cache': 'conflation/oregon/cache/100011430-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100011430'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
