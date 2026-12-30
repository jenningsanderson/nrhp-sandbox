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
 {'gersId':'b51f63ef-7a90-4e4d-8863-1337004e7c18','version':2,
  'outline':[[-122.8861905,45.2455625],[-122.8862818,45.2455602],[-122.8862796,45.2455151],[-122.8864471,45.2455109],[-122.8864393,45.245358],[-122.8863069,45.2453614],[-122.88631,45.2454231],[-122.8861764,45.2454265],[-122.8861784,45.2454658],[-122.8861066,45.2454676],[-122.88611,45.2455364],[-122.8861891,45.2455344],[-122.8861905,45.2455625]]},
]
footprints.use(FOOTPRINTS, name='Zorn, Casper, Farmhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003355'; AZ=45
# Zorn, Casper, Farmhouse, St. Paul - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Farmhouse 2st clapboard 80ft long modified H, east front, flat-roof porches/veranda 42ft north, dark-green shutters 4/4 sash, ridge chimneys, 4st windmill tower beside; photos E/N site
# Footprint rooted: queue area 363m2 height 7.318283557891846 floors None score 75.3 front edge 9 (normal 0deg) GERS b51f63ef-7a90-4e4d-8863-1337004e7c18
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.2, 0.32, 0.22),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=9.6; FRONT=9
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-2.25,-2.45,21.01,25.45,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.535)  # gable ridge -88deg
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=7.2m floor0
panels(b,0,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=7.2m floor1
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.0m floor0
panels(b,1,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.0m floor1
panels(b,2,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=13.1m floor0
panels(b,2,4,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=13.1m floor1
panels(b,3,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=16.9m floor0
panels(b,3,5,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=16.9m floor1
panels(b,4,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=10.4m floor0
panels(b,4,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=10.4m floor1
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=6.8m floor0
panels(b,5,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=6.8m floor1
panels(b,6,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=10.5m floor0
panels(b,6,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=10.5m floor1
panels(b,7,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=4.3m floor0
panels(b,7,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=4.3m floor1
panels(b,8,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=5.6m floor0
panels(b,8,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=5.6m floor1
panels(b,9,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 9 L=7.6m floor0
panels(b,9,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=7.6m floor1
panels(b,10,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=6.2m floor0
panels(b,10,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=6.2m floor1
panels(b,11,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=3.1m floor0
panels(b,11,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=3.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.82,0.9); b.box('wall',_x,_y,0,10.00,3.0,3.0,yaw=fyaw)  # square/bell/windmill tower
_x,_y=_fp(0.82,0.9); cone(b,_x,_y,2.3,10.00,11.80,mat='roof',n=4,phase=fyaw)  # tower pyramid cap
_x,_y=_fp(0.82,2.35); b.box('glass',_x,_y,7.20,9.20,1.1,0.18,yaw=fyaw)
b.chimney(-2.47-b.cx,3.68-b.cy,10.45)  # chimney 1 on ridge
b.chimney(-2.03-b.cx,-8.57-b.cy,10.45)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): 42ft veranda absent; wide columned veranda + shutter band added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=1.75,h=3.2,depth=2.25,ncols=7); band2(b,3.25,3.55,'trim',0.15)

finish(b,EAVE,TOTAL,['Farmhouse 2st clapboard 80ft long modified H, east front, flat-roof porches/veranda 42ft north, dark-green shutters 4/4 sash, ridge chimneys, 4st windmill tower beside; photos E/N site','Queue footprint 363m2 height 7.318283557891846 floors None score 75.3 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.318283557891846')
