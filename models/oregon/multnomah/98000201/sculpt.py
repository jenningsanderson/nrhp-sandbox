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
 {'gersId':'f7f13864-93ed-4be2-976b-bde1ca62f6d0','version':1,
  'outline':[[-122.6844161,45.5146149],[-122.6840833,45.5145264],[-122.6839617,45.514751],[-122.6839716,45.5147536],[-122.6842925,45.5148389],[-122.6843227,45.5147832],[-122.6843528,45.5147912],[-122.6843759,45.5147486],[-122.6841097,45.5146778],[-122.6841259,45.5146478],[-122.684364,45.5147111],[-122.6844161,45.5146149]]},
]
footprints.use(FOOTPRINTS, name='Jeanne Manor Apartment Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='98000201'; AZ=35
# Jeanne Manor Apartment Building, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 7st Moderne tan brick U Park facade 8 bays 7 pilasters stepped corners corner windows deco entry pediment
b=B(REF,wall=(0.76, 0.62, 0.45),roof=(0.35, 0.33, 0.3),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.35, 0.35))
EAVE=23.6; TOTAL=25.2; FRONT=1  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,8,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 0 L=27.7m floor0
panels(b,0,8,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 0 L=27.7m floor1
panels(b,0,8,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 0 L=27.7m floor2
panels(b,0,8,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 0 L=27.7m floor3
panels(b,0,8,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 0 L=27.7m floor4
panels(b,0,8,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 0 L=27.7m floor5
panels(b,0,8,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 0 L=27.7m floor6
panels(b,1,7,0.4,3.4,w=1.5,arch=False,door_at=3)  # edge 1 L=26.6m floor0
panels(b,1,7,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 1 L=26.6m floor1
panels(b,1,7,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 1 L=26.6m floor2
panels(b,1,7,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 1 L=26.6m floor3
panels(b,1,7,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 1 L=26.6m floor4
panels(b,1,7,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 1 L=26.6m floor5
panels(b,1,7,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 1 L=26.6m floor6
panels(b,3,7,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 3 L=26.7m floor0
panels(b,3,7,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 3 L=26.7m floor1
panels(b,3,7,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 3 L=26.7m floor2
panels(b,3,7,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 3 L=26.7m floor3
panels(b,3,7,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 3 L=26.7m floor4
panels(b,3,7,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 3 L=26.7m floor5
panels(b,3,7,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 3 L=26.7m floor6
panels(b,4,2,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 4 L=6.6m floor0
panels(b,4,2,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 4 L=6.6m floor1
panels(b,4,2,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 4 L=6.6m floor2
panels(b,4,2,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 4 L=6.6m floor3
panels(b,4,2,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 4 L=6.6m floor4
panels(b,4,2,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 4 L=6.6m floor5
panels(b,4,2,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 4 L=6.6m floor6
panels(b,6,1,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 6 L=5.0m floor0
panels(b,6,1,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 6 L=5.0m floor1
panels(b,6,1,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 6 L=5.0m floor2
panels(b,6,1,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 6 L=5.0m floor3
panels(b,6,1,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 6 L=5.0m floor4
panels(b,6,1,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 6 L=5.0m floor5
panels(b,6,1,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 6 L=5.0m floor6
panels(b,7,6,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 7 L=22.2m floor0
panels(b,7,6,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 7 L=22.2m floor1
panels(b,7,6,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 7 L=22.2m floor2
panels(b,7,6,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 7 L=22.2m floor3
panels(b,7,6,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 7 L=22.2m floor4
panels(b,7,6,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 7 L=22.2m floor5
panels(b,7,6,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 7 L=22.2m floor6
panels(b,8,1,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 8 L=3.5m floor0
panels(b,8,1,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 8 L=3.5m floor1
panels(b,8,1,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 8 L=3.5m floor2
panels(b,8,1,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 8 L=3.5m floor3
panels(b,8,1,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 8 L=3.5m floor4
panels(b,8,1,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 8 L=3.5m floor5
panels(b,8,1,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 8 L=3.5m floor6
panels(b,9,6,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 9 L=19.8m floor0
panels(b,9,6,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 9 L=19.8m floor1
panels(b,9,6,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 9 L=19.8m floor2
panels(b,9,6,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 9 L=19.8m floor3
panels(b,9,6,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 9 L=19.8m floor4
panels(b,9,6,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 9 L=19.8m floor5
panels(b,9,6,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 9 L=19.8m floor6
panels(b,10,3,0.4,3.4,w=1.5,arch=False,door_at=None)  # edge 10 L=11.4m floor0
panels(b,10,3,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 10 L=11.4m floor1
panels(b,10,3,7.1,9.1,w=1.3,arch=False,door_at=None)  # edge 10 L=11.4m floor2
panels(b,10,3,10.0,12.0,w=1.3,arch=False,door_at=None)  # edge 10 L=11.4m floor3
panels(b,10,3,12.899999999999999,14.899999999999999,w=1.3,arch=False,door_at=None)  # edge 10 L=11.4m floor4
panels(b,10,3,15.8,17.8,w=1.3,arch=False,door_at=None)  # edge 10 L=11.4m floor5
panels(b,10,3,18.7,20.7,w=1.3,arch=False,door_at=None)  # edge 10 L=11.4m floor6
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(7):
 t=0.06+0.88*k/6; x=a[0]+(c[0]-a[0])*t+n[0]*0.22; y=a[1]+(c[1]-a[1])*t+n[1]*0.22; b.box('trim',x,y,0,EAVE,0.55,0.45,yaw=yaw)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=(a[0]+c[0])/2+n[0]*0.3; y=(a[1]+c[1])/2+n[1]*0.3; b.box('trim',x,y,EAVE,EAVE+1.1,L*0.42,0.6,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos 7st Moderne tan brick U Park facade 8 bays 7 pilasters stepped corners corner windows deco entry pediment', 'Queue footprint 682m2 height 25.2 floors 7 score 105.6 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
