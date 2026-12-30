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
 {'gersId':'1183c53e-47d1-4433-98fe-ccc92929e767','version':1,
  'outline':[[-122.6453583,45.5220342],[-122.6453589,45.5219391],[-122.6452311,45.5219388],[-122.6452305,45.5220338],[-122.6453583,45.5220342]]},
]
footprints.use(FOOTPRINTS, name='Juniper House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100011448'; AZ=35
# Juniper House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE Oregon SHPO Craftsman foursquare 2.5st hip dormers v-notch siding full porch classical columns oriels colour inferred
b=B(REF,wall=(0.6, 0.62, 0.55),roof=(0.32, 0.3, 0.27),trim=(0.9, 0.87, 0.8),accent=(0.3, 0.35, 0.3))
EAVE=6.6; TOTAL=9.4; FRONT=1  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 0 L=10.5m floor0
panels(b,0,3,4,5.8,w=1.0,arch=False,door_at=None)  # edge 0 L=10.5m floor1
panels(b,1,3,1,2.7,w=1.1,arch=False,door_at=1)  # edge 1 L=10.0m floor0
panels(b,1,3,4,5.8,w=1.0,arch=False,door_at=None)  # edge 1 L=10.0m floor1
panels(b,2,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 2 L=10.5m floor0
panels(b,2,3,4,5.8,w=1.0,arch=False,door_at=None)  # edge 2 L=10.5m floor1
panels(b,3,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 3 L=10.0m floor0
panels(b,3,3,4,5.8,w=1.0,arch=False,door_at=None)  # edge 3 L=10.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(4):
 t=0.18+0.64*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*1.9; y=a[1]+(c[1]-a[1])*t+n[1]*1.9; b.box('trim',x,y,0,EAVE-0.4,0.38,0.38)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(2):
 t=0.28+0.44*(k/1 if 2>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['SUBSTITUTE Oregon SHPO Craftsman foursquare 2.5st hip dormers v-notch siding full porch classical columns oriels colour inferred', 'Queue footprint 105m2 height 10.2 floors 2 score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=686810']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011448.pdf', 'cache': 'conflation/oregon/cache/100011448-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/100011448'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
