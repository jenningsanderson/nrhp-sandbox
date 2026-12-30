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
 {'gersId':'2a3e7ade-3275-4dd8-a720-d853160d1e10','version':1,
  'outline':[[-122.7020461,45.5096573],[-122.7020433,45.5097288],[-122.7021617,45.5097314],[-122.7021605,45.5097363],[-122.7022469,45.5097376],[-122.7022473,45.5097112],[-122.7023239,45.5097126],[-122.7023261,45.5096607],[-122.702248,45.5096593],[-122.7022488,45.5096436],[-122.7021011,45.5096405],[-122.702099,45.5096582],[-122.7020461,45.5096573]]},
]
footprints.use(FOOTPRINTS, name='Keating, John A. and Hattie Mae, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100005019'; AZ=35
# Keating, John A. and Hattie Mae, House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO Shingle Arts Crafts wood shingles hip jerkinhead mock thatch polygonal bay eyelid dormers string course chimneys
b=B(REF,wall=(0.5, 0.44, 0.36),roof=(0.42, 0.36, 0.28),trim=(0.85, 0.8, 0.7),accent=(0.4, 0.28, 0.2))
EAVE=7.0; TOTAL=9.4; FRONT=0  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,1,2.8,w=1.1,arch=False,door_at=1)  # edge 0 L=7.9m floor0
panels(b,0,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 0 L=7.9m floor1
panels(b,1,3,1,2.8,w=1.1,arch=False,door_at=None)  # edge 1 L=9.2m floor0
panels(b,1,3,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 1 L=9.2m floor1
panels(b,3,2,1,2.8,w=1.1,arch=False,door_at=None)  # edge 3 L=6.7m floor0
panels(b,3,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 3 L=6.7m floor1
panels(b,5,2,1,2.8,w=1.1,arch=False,door_at=None)  # edge 5 L=6.0m floor0
panels(b,5,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 5 L=6.0m floor1
panels(b,6,2,1,2.8,w=1.1,arch=False,door_at=None)  # edge 6 L=5.7m floor0
panels(b,6,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 6 L=5.7m floor1
panels(b,7,2,1,2.8,w=1.1,arch=False,door_at=None)  # edge 7 L=6.1m floor0
panels(b,7,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 7 L=6.1m floor1
panels(b,9,3,1,2.8,w=1.1,arch=False,door_at=None)  # edge 9 L=11.5m floor0
panels(b,9,3,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 9 L=11.5m floor1
panels(b,11,1,1,2.8,w=1.1,arch=False,door_at=None)  # edge 11 L=4.1m floor0
panels(b,11,1,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 11 L=4.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(2):
 t=0.28+0.44*(k/1 if 2>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
for _dx,_dy in [(-3, 0), (3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO Shingle Arts Crafts wood shingles hip jerkinhead mock thatch polygonal bay eyelid dormers string course chimneys', 'Queue footprint 188m2 height 8.3 floors 2 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=53173']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005019.pdf', 'cache': 'conflation/oregon/cache/100005019-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100005019'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
