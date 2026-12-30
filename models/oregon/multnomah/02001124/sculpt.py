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
 {'gersId':'05440a09-3858-4a36-b7e1-2746f5f3e26f','version':1,
  'outline':[[-122.6651672,45.5391154],[-122.6651665,45.5392488],[-122.6652724,45.5392491],[-122.6652731,45.5391157],[-122.6651672,45.5391154]]},
]
footprints.use(FOOTPRINTS, name='Keck, H.C., House--Mt. Olivet Parsonage')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='02001124'; AZ=35
# Keck, H.C., House--Mt. Olivet Parsonage, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: SUBSTITUTE nomination blank Queen Anne 1899 2st wood porch bay dormer inferred needs check
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.32, 0.3, 0.28),trim=(0.93, 0.9, 0.84),accent=(0.4, 0.3, 0.25))
EAVE=6.2; TOTAL=9.1; FRONT=3  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,5,1,2.7,w=1.0,arch=False,door_at=None)  # edge 0 L=14.7m floor0
panels(b,0,5,4,5.7,w=1.0,arch=False,door_at=None)  # edge 0 L=14.7m floor1
panels(b,1,3,1,2.7,w=1.0,arch=False,door_at=None)  # edge 1 L=8.3m floor0
panels(b,1,3,4,5.7,w=1.0,arch=False,door_at=None)  # edge 1 L=8.3m floor1
panels(b,2,5,1,2.7,w=1.0,arch=False,door_at=None)  # edge 2 L=14.7m floor0
panels(b,2,5,4,5.7,w=1.0,arch=False,door_at=None)  # edge 2 L=14.7m floor1
panels(b,3,3,1,2.7,w=1.0,arch=False,door_at=1)  # edge 3 L=8.3m floor0
panels(b,3,3,4,5.7,w=1.0,arch=False,door_at=None)  # edge 3 L=8.3m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(1):
 t=0.28+0.44*(k/1 if 1>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['SUBSTITUTE nomination blank Queen Anne 1899 2st wood porch bay dormer inferred needs check', 'Queue footprint 123m2 height 9.1 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=[{'kind': 'substituteWeb', 'note': 'NPS nomination Text/Photos not digitized (.bad/blank in cache); substitute labelled', 'urls': ['https://en.wikipedia.org/wiki/H._C._Keck_House']}, {'kind': 'nominationText', 'url': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001124.pdf', 'cache': 'conflation/oregon/cache/02001124-Text.pdf.bad'}, {'kind': 'nrhpAsset', 'url': 'https://npgallery.nps.gov/AssetDetail/NRIS/02001124'}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
