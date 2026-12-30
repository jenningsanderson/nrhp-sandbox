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
 {'gersId':'495c2ab9-a0f8-42c8-9989-bc9777235529','version':1,
  'outline':[[-121.5135434,45.7087806],[-121.5136584,45.7087808],[-121.5136589,45.7085536],[-121.5136574,45.7085181],[-121.5134791,45.7085179],[-121.5134638,45.7085186],[-121.5134637,45.7085762],[-121.5135066,45.7085762],[-121.5135063,45.7087806],[-121.5135434,45.7087806]]},
]
footprints.use(FOOTPRINTS, name='Butler Bank')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='99001713'; AZ=170
# Butler Bank, Hood River — bespoke manual sculpt, tranche17
# Evidence read/viewed: Egyptian Revival bank 1924 Doyle, 2st+mezzanine 40x94ft+10x22 east extension, flat built-up roof, sandstone facing N/E coursed, stucco rear, cavetto cornice winged corners, massive fluted columns north entrance, straight-top openings no trim, tall windows. Photos north/east stone entrance columns
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.45, 0.43, 0.4),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.3, 0.28))
EAVE=8.6; TOTAL=9.2; FRONT=0  # front edge outward normal [0.0, 1.0], L=8.9m
b.walls(EAVE,mat='wall')
b.flat_roof(EAVE)
panels(b,0,2,0.85,3.25,w=1.10,arch=False,door_at=1)  # edge 0 L=8.9m floor0
panels(b,0,2,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 0 L=8.9m floor1
panels(b,1,7,0.85,3.25,w=1.10,arch=False,door_at=None)  # edge 1 L=25.1m floor0
panels(b,1,7,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 1 L=25.1m floor1
panels(b,2,1,0.85,3.25,w=1.10,arch=False,door_at=None)  # edge 2 L=3.9m floor0
panels(b,2,1,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 2 L=3.9m floor1
panels(b,3,4,0.85,3.25,w=1.10,arch=False,door_at=None)  # edge 3 L=13.9m floor0
panels(b,3,4,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 3 L=13.9m floor1
panels(b,5,2,0.85,3.25,w=1.10,arch=False,door_at=None)  # edge 5 L=6.4m floor0
panels(b,5,2,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 5 L=6.4m floor1
panels(b,6,1,0.85,3.25,w=1.10,arch=False,door_at=None)  # edge 6 L=3.3m floor0
panels(b,6,1,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 6 L=3.3m floor1
panels(b,7,6,0.85,3.25,w=1.10,arch=False,door_at=None)  # edge 7 L=22.6m floor0
panels(b,7,6,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 7 L=22.6m floor1
panels(b,8,1,0.85,3.25,w=1.10,arch=False,door_at=None)  # edge 8 L=2.9m floor0
panels(b,8,1,5.15,7.55,w=1.10,arch=False,door_at=None)  # edge 8 L=2.9m floor1
band(b,EAVE-0.7,EAVE+0.3,'trim',0.22)  # cavetto cornice
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
for dx in (-1.6,1.6): b.box('trim',mx+dx*(c[0]-a[0])/L+n[0]*0.8,my+dx*(c[1]-a[1])/L+n[1]*0.8,0,7.8,0.8,0.8)  # massive fluted entrance columns
# Independent review fix (tranche17): cavetto cornice/winged corners were a plain band and flat roof hollow at parapet; widened cavetto, added winged corner blocks and ear-clipped roof cap.
cap(b,EAVE-0.15); band2(b,EAVE-0.85,EAVE+0.35,'trim',0.30); a,c=b.edges()[FRONT]; n,L=b.outward(a,c)
for _t in (0.03,0.97): b.box('trim',a[0]+(c[0]-a[0])*_t+n[0]*0.35,a[1]+(c[1]-a[1])*_t+n[1]*0.35,EAVE-0.9,EAVE+0.55,0.9,0.9,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
finish(b,EAVE,TOTAL,['Egyptian Revival bank 1924 Doyle, 2st+mezzanine 40x94ft+10x22 east extension, flat built-up roof, sandstone facing N/E coursed, stucco rear, cavetto cornice winged corners, massive fluted columns north entrance, straight-top openings no trim, tall windows. Photos north/east stone entrance columns', 'Queue footprint 367m2 height None floors None score 76.9 front edge 0 extents 29.0x15.2m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
