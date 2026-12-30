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
 {'gersId':'63129652-7c72-4b11-8459-865053da40b7','version':1,
  'outline':[[-122.638335,45.5282728],[-122.6386522,45.5281501],[-122.6384816,45.5279334],[-122.6383399,45.5279882],[-122.6384265,45.5280981],[-122.6382508,45.528166],[-122.638335,45.5282728]]},
]
footprints.use(FOOTPRINTS, name='Lindquist Apartment House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93000022'; AZ=35
# Lindquist Apartment House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Spanish Revival 3st red brick L flat parapet corner towers finials quoining arch entry balconette
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.3, 0.28),trim=(0.85, 0.8, 0.7),accent=(0.35, 0.3, 0.25))
EAVE=9.4; TOTAL=11.0; FRONT=2  # front edge chosen by compass -45deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,8,1,2.8,w=1.0,arch=False,door_at=None)  # edge 0 L=28.2m floor0
panels(b,0,8,4,5.8,w=1.0,arch=False,door_at=None)  # edge 0 L=28.2m floor1
panels(b,0,8,7,8.8,w=1.0,arch=False,door_at=None)  # edge 0 L=28.2m floor2
panels(b,1,8,1,2.8,w=1.0,arch=False,door_at=None)  # edge 1 L=27.4m floor0
panels(b,1,8,4,5.8,w=1.0,arch=False,door_at=None)  # edge 1 L=27.4m floor1
panels(b,1,8,7,8.8,w=1.0,arch=False,door_at=None)  # edge 1 L=27.4m floor2
panels(b,2,4,1,2.8,w=1.0,arch=False,door_at=2)  # edge 2 L=12.6m floor0
panels(b,2,4,4,5.8,w=1.0,arch=False,door_at=None)  # edge 2 L=12.6m floor1
panels(b,2,4,7,8.8,w=1.0,arch=False,door_at=None)  # edge 2 L=12.6m floor2
panels(b,3,4,1,2.8,w=1.0,arch=False,door_at=None)  # edge 3 L=13.9m floor0
panels(b,3,4,4,5.8,w=1.0,arch=False,door_at=None)  # edge 3 L=13.9m floor1
panels(b,3,4,7,8.8,w=1.0,arch=False,door_at=None)  # edge 3 L=13.9m floor2
panels(b,4,4,1,2.8,w=1.0,arch=False,door_at=None)  # edge 4 L=15.6m floor0
panels(b,4,4,4,5.8,w=1.0,arch=False,door_at=None)  # edge 4 L=15.6m floor1
panels(b,4,4,7,8.8,w=1.0,arch=False,door_at=None)  # edge 4 L=15.6m floor2
panels(b,5,4,1,2.8,w=1.0,arch=False,door_at=None)  # edge 5 L=13.5m floor0
panels(b,5,4,4,5.8,w=1.0,arch=False,door_at=None)  # edge 5 L=13.5m floor1
panels(b,5,4,7,8.8,w=1.0,arch=False,door_at=None)  # edge 5 L=13.5m floor2
for _dx,_dy in [(-7,-5),(7,-5),(-7,5),(7,5)]:
 b.box('wall',b.cx+_dx,b.cy+_dy,0,TOTAL+0.8,3.0,3.0); cone(b,b.cx+_dx,b.cy+_dy,1.7,TOTAL+0.8,TOTAL+1.7,mat='trim',n=4)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(7):
 t=0.06+0.88*k/6; x=a[0]+(c[0]-a[0])*t+n[0]*0.22; y=a[1]+(c[1]-a[1])*t+n[1]*0.22; b.box('trim',x,y,0,EAVE,0.55,0.45,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Spanish Revival 3st red brick L flat parapet corner towers finials quoining arch entry balconette', 'Queue footprint 560m2 height 9.9 floors None score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
