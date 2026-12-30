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
 {'gersId':'b5e6b4f7-5fea-4962-8403-c787c0232706','version':3,
  'outline':[[-122.8752544,42.3216683],[-122.875306,42.3217228],[-122.8753888,42.3216797],[-122.8754281,42.3216596],[-122.8754109,42.321641],[-122.8753887,42.3216169],[-122.8753773,42.3216045],[-122.8753887,42.3215986],[-122.8754522,42.3215655],[-122.8753886,42.3214983],[-122.8753651,42.3214735],[-122.8753322,42.3214906],[-122.8752917,42.3215118],[-122.8752782,42.3214976],[-122.8752404,42.3214577],[-122.875116,42.3215225],[-122.8751422,42.3215502],[-122.8751567,42.3215655],[-122.8751676,42.321577],[-122.8750945,42.3216151],[-122.875181,42.3217065],[-122.8752544,42.3216683]]},
]
footprints.use(FOOTPRINTS, name='Medford Plaza Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='04000614'; AZ=35
# Medford Plaza Apartments, Medford — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos International 7st concrete cross horizontal bands lobby brick canopy steel sash Overture height contradicted
b=B(REF,wall=(0.84, 0.82, 0.78),roof=(0.4, 0.38, 0.35),trim=(0.62, 0.58, 0.52),accent=(0.55, 0.3, 0.22))
EAVE=19.6; TOTAL=20.6; FRONT=8  # front edge chosen by compass 180deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,2,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 0 L=7.4m floor0
panels(b,0,2,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 0 L=7.4m floor1
panels(b,0,2,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 0 L=7.4m floor2
panels(b,0,2,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 0 L=7.4m floor3
panels(b,0,2,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 0 L=7.4m floor4
panels(b,0,2,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 0 L=7.4m floor5
panels(b,0,2,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 0 L=7.4m floor6
panels(b,1,2,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 1 L=8.3m floor0
panels(b,1,2,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 1 L=8.3m floor1
panels(b,1,2,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 1 L=8.3m floor2
panels(b,1,2,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 1 L=8.3m floor3
panels(b,1,2,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 1 L=8.3m floor4
panels(b,1,2,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 1 L=8.3m floor5
panels(b,1,2,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 1 L=8.3m floor6
panels(b,2,1,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 2 L=3.9m floor0
panels(b,2,1,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 2 L=3.9m floor1
panels(b,2,1,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 2 L=3.9m floor2
panels(b,2,1,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 2 L=3.9m floor3
panels(b,2,1,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 2 L=3.9m floor4
panels(b,2,1,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 2 L=3.9m floor5
panels(b,2,1,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 2 L=3.9m floor6
panels(b,4,1,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 4 L=3.2m floor0
panels(b,4,1,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 4 L=3.2m floor1
panels(b,4,1,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 4 L=3.2m floor2
panels(b,4,1,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 4 L=3.2m floor3
panels(b,4,1,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 4 L=3.2m floor4
panels(b,4,1,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 4 L=3.2m floor5
panels(b,4,1,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 4 L=3.2m floor6
panels(b,7,2,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 7 L=6.4m floor0
panels(b,7,2,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 7 L=6.4m floor1
panels(b,7,2,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 7 L=6.4m floor2
panels(b,7,2,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 7 L=6.4m floor3
panels(b,7,2,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 7 L=6.4m floor4
panels(b,7,2,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 7 L=6.4m floor5
panels(b,7,2,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 7 L=6.4m floor6
panels(b,8,2,0.6,4.2,w=1.8,arch=False,door_at=1)  # edge 8 L=9.1m floor0
panels(b,8,2,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 8 L=9.1m floor1
panels(b,8,2,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 8 L=9.1m floor2
panels(b,8,2,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 8 L=9.1m floor3
panels(b,8,2,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 8 L=9.1m floor4
panels(b,8,2,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 8 L=9.1m floor5
panels(b,8,2,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 8 L=9.1m floor6
panels(b,9,1,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 9 L=3.4m floor0
panels(b,9,1,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 9 L=3.4m floor1
panels(b,9,1,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 9 L=3.4m floor2
panels(b,9,1,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 9 L=3.4m floor3
panels(b,9,1,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 9 L=3.4m floor4
panels(b,9,1,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 9 L=3.4m floor5
panels(b,9,1,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 9 L=3.4m floor6
panels(b,10,1,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 10 L=3.3m floor0
panels(b,10,1,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 10 L=3.3m floor1
panels(b,10,1,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 10 L=3.3m floor2
panels(b,10,1,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 10 L=3.3m floor3
panels(b,10,1,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 10 L=3.3m floor4
panels(b,10,1,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 10 L=3.3m floor5
panels(b,10,1,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 10 L=3.3m floor6
panels(b,11,1,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 11 L=4.1m floor0
panels(b,11,1,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 11 L=4.1m floor1
panels(b,11,1,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 11 L=4.1m floor2
panels(b,11,1,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 11 L=4.1m floor3
panels(b,11,1,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 11 L=4.1m floor4
panels(b,11,1,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 11 L=4.1m floor5
panels(b,11,1,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 11 L=4.1m floor6
panels(b,13,1,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 13 L=5.4m floor0
panels(b,13,1,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 13 L=5.4m floor1
panels(b,13,1,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 13 L=5.4m floor2
panels(b,13,1,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 13 L=5.4m floor3
panels(b,13,1,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 13 L=5.4m floor4
panels(b,13,1,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 13 L=5.4m floor5
panels(b,13,1,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 13 L=5.4m floor6
panels(b,14,3,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 14 L=12.5m floor0
panels(b,14,3,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 14 L=12.5m floor1
panels(b,14,3,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 14 L=12.5m floor2
panels(b,14,3,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 14 L=12.5m floor3
panels(b,14,3,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 14 L=12.5m floor4
panels(b,14,3,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 14 L=12.5m floor5
panels(b,14,3,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 14 L=12.5m floor6
panels(b,15,1,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 15 L=3.7m floor0
panels(b,15,1,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 15 L=3.7m floor1
panels(b,15,1,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 15 L=3.7m floor2
panels(b,15,1,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 15 L=3.7m floor3
panels(b,15,1,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 15 L=3.7m floor4
panels(b,15,1,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 15 L=3.7m floor5
panels(b,15,1,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 15 L=3.7m floor6
panels(b,18,2,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 18 L=7.3m floor0
panels(b,18,2,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 18 L=7.3m floor1
panels(b,18,2,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 18 L=7.3m floor2
panels(b,18,2,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 18 L=7.3m floor3
panels(b,18,2,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 18 L=7.3m floor4
panels(b,18,2,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 18 L=7.3m floor5
panels(b,18,2,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 18 L=7.3m floor6
panels(b,19,3,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 19 L=12.4m floor0
panels(b,19,3,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 19 L=12.4m floor1
panels(b,19,3,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 19 L=12.4m floor2
panels(b,19,3,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 19 L=12.4m floor3
panels(b,19,3,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 19 L=12.4m floor4
panels(b,19,3,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 19 L=12.4m floor5
panels(b,19,3,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 19 L=12.4m floor6
panels(b,20,2,0.6,4.2,w=1.8,arch=False,door_at=None)  # edge 20 L=7.4m floor0
panels(b,20,2,5.4,7.1,w=1.5,arch=False,door_at=None)  # edge 20 L=7.4m floor1
panels(b,20,2,7.75,9.45,w=1.5,arch=False,door_at=None)  # edge 20 L=7.4m floor2
panels(b,20,2,10.100000000000001,11.8,w=1.5,arch=False,door_at=None)  # edge 20 L=7.4m floor3
panels(b,20,2,12.450000000000001,14.15,w=1.5,arch=False,door_at=None)  # edge 20 L=7.4m floor4
panels(b,20,2,14.8,16.5,w=1.5,arch=False,door_at=None)  # edge 20 L=7.4m floor5
panels(b,20,2,17.15,18.85,w=1.5,arch=False,door_at=None)  # edge 20 L=7.4m floor6
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=(a[0]+c[0])/2+n[0]*1.2; y=(a[1]+c[1])/2+n[1]*1.2; prism(b,x,y,2.6,4.3,4.7,mat='trim',n=14); b.box('accent',x-n[0]*0.8,y-n[1]*0.8,0,4.3,5.5,0.5,yaw=yaw)
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination+photos International 7st concrete cross horizontal bands lobby brick canopy steel sash Overture height contradicted', 'Queue footprint 523m2 height 14.175230979919434 floors None score 119.6 front edge 8'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
