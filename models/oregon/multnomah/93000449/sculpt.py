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
 {'gersId':'0f329142-50cd-4f42-ae2a-1e3a4d64cd9c','version':3,
  'outline':[[-122.6902882,45.4997108],[-122.6906154,45.4997204],[-122.6906223,45.4996064],[-122.6903949,45.4995997],[-122.6903968,45.499567],[-122.690621,45.4995736],[-122.6906278,45.4994596],[-122.6903039,45.4994501],[-122.6902882,45.4997108]]},
]
footprints.use(FOOTPRINTS, name='Marquam Manor')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93000449'; AZ=35
# Marquam Manor, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Moderne 4st brick 5 bays pilasters varied parapet pinnacles arch entry Overture height contradicted
b=B(REF,wall=(0.76, 0.58, 0.4),roof=(0.36, 0.34, 0.31),trim=(0.88, 0.82, 0.7),accent=(0.4, 0.32, 0.26))
EAVE=12.4; TOTAL=13.6; FRONT=7  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,7,0.6,3.4,w=1.2,arch=False,door_at=None)  # edge 0 L=25.6m floor0
panels(b,0,7,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 0 L=25.6m floor1
panels(b,0,7,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 0 L=25.6m floor2
panels(b,0,7,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 0 L=25.6m floor3
panels(b,1,3,0.6,3.4,w=1.2,arch=False,door_at=None)  # edge 1 L=12.6m floor0
panels(b,1,3,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 1 L=12.6m floor1
panels(b,1,3,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 1 L=12.6m floor2
panels(b,1,3,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 1 L=12.6m floor3
panels(b,2,5,0.6,3.4,w=1.2,arch=False,door_at=None)  # edge 2 L=17.8m floor0
panels(b,2,5,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 2 L=17.8m floor1
panels(b,2,5,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 2 L=17.8m floor2
panels(b,2,5,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 2 L=17.8m floor3
panels(b,3,1,0.6,3.4,w=1.2,arch=False,door_at=None)  # edge 3 L=3.6m floor0
panels(b,3,1,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 3 L=3.6m floor1
panels(b,3,1,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 3 L=3.6m floor2
panels(b,3,1,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 3 L=3.6m floor3
panels(b,4,5,0.6,3.4,w=1.2,arch=False,door_at=None)  # edge 4 L=17.5m floor0
panels(b,4,5,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 4 L=17.5m floor1
panels(b,4,5,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 4 L=17.5m floor2
panels(b,4,5,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 4 L=17.5m floor3
panels(b,5,3,0.6,3.4,w=1.2,arch=False,door_at=None)  # edge 5 L=12.6m floor0
panels(b,5,3,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 5 L=12.6m floor1
panels(b,5,3,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 5 L=12.6m floor2
panels(b,5,3,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 5 L=12.6m floor3
panels(b,6,7,0.6,3.4,w=1.2,arch=False,door_at=None)  # edge 6 L=25.3m floor0
panels(b,6,7,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 6 L=25.3m floor1
panels(b,6,7,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 6 L=25.3m floor2
panels(b,6,7,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 6 L=25.3m floor3
panels(b,7,8,0.6,3.4,w=1.2,arch=False,door_at=4)  # edge 7 L=28.8m floor0
panels(b,7,8,4.6,6.6,w=1.1,arch=False,door_at=None)  # edge 7 L=28.8m floor1
panels(b,7,8,7.6,9.6,w=1.1,arch=False,door_at=None)  # edge 7 L=28.8m floor2
panels(b,7,8,10.6,12.0,w=1.1,arch=False,door_at=None)  # edge 7 L=28.8m floor3
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(7):
 t=0.06+0.88*k/6; x=a[0]+(c[0]-a[0])*t+n[0]*0.22; y=a[1]+(c[1]-a[1])*t+n[1]*0.22; b.box('trim',x,y,0,EAVE,0.55,0.45,yaw=yaw)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.12,0.5,0.88):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.2; y=a[1]+(c[1]-a[1])*t+n[1]*0.2; cone(b,x,y,0.55,EAVE,EAVE+1.3,mat='trim',n=4)
finish(b,EAVE,TOTAL,['Nomination+photos Moderne 4st brick 5 bays pilasters varied parapet pinnacles arch entry Overture height contradicted', 'Queue footprint 674m2 height 5.486035346984863 floors 4 score 118.8 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
