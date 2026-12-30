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
 {'gersId':'c0d80f3c-9d75-4c7e-a219-1e6ee62e497d','version':2,
  'outline':[[-122.7057074,45.5303882],[-122.7057138,45.5304042],[-122.705734,45.5304322],[-122.7057418,45.5304334],[-122.7059149,45.530395],[-122.7058727,45.530296],[-122.7058898,45.5302916],[-122.7058711,45.5302569],[-122.7058502,45.53026],[-122.7058374,45.5302279],[-122.7057482,45.5302525],[-122.7056702,45.5302702],[-122.7056717,45.5303106],[-122.7056801,45.5303294],[-122.7056706,45.5303309],[-122.7056959,45.5303897],[-122.7057074,45.5303882]]},
]
footprints.use(FOOTPRINTS, name='Hahn, Henry, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93000918'; AZ=45
# Hahn, Henry, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Arts&Crafts 2.5st brick base/cedar shingle/half-timber gables, hip+gable roofs, east front central hip porch flanked slanted+curved 2st bays, full front porch; photos context+1905 construction NW
# Footprint rooted: queue area 300m2 height 7.125089168548584 floors 1 score 75.6 front edge 11 (normal 0deg) GERS c0d80f3c-9d75-4c7e-a219-1e6ee62e497d
b=B(REF,wall=(0.58, 0.48, 0.36),roof=(0.25, 0.23, 0.22),trim=(0.82, 0.78, 0.68),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.0; TOTAL=11.0; FRONT=11
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-1.96,-0.21,14.96,16.44,EAVE,TOTAL,axis='x',over=0.38,yaw=0.305)  # main gable longest-edge axis 17deg
gable_prism(b,-1.96,-0.21,10.11,7.78,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=1.875)  # cross gable
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=3.5m floor0
panels(b,1,1,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=3.5m floor1
panels(b,3,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=14.2m floor0
panels(b,3,4,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=14.2m floor1
panels(b,4,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=11.4m floor0
panels(b,4,3,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=11.4m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.1m floor0
panels(b,6,1,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.1m floor1
panels(b,8,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=3.7m floor0
panels(b,8,1,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=3.7m floor1
panels(b,9,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=7.5m floor0
panels(b,9,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=7.5m floor1
panels(b,10,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=6.4m floor0
panels(b,10,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=6.4m floor1
panels(b,11,1,0.85,2.55,w=1.05,arch=False,door_at=0,doors=None)  # edge 11 L=4.5m floor0
panels(b,11,1,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=4.5m floor1
panels(b,14,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 14 L=6.8m floor0
panels(b,14,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 14 L=6.8m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.22,0.55); prism(b,_x,_y,1.45,0,7.00,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.22,1.85); b.box('glass',_x,_y,1.05,3.15,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.22,1.85); b.box('glass',_x,_y,4.06,6.10,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.78,0.55); prism(b,_x,_y,1.45,0,7.00,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.78,1.85); b.box('glass',_x,_y,1.05,3.15,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.78,1.85); b.box('glass',_x,_y,4.06,6.10,1.0,0.18,yaw=fyaw)
b.chimney(-6.21-b.cx,-1.54-b.cy,11.85)  # chimney 1 on ridge
b.chimney(2.29-b.cx,1.13-b.cy,11.85)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): full front porch and flanking bays missing on short front edge; wide columned porch + central bay added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=2.1,h=3.3,depth=2.4,ncols=6); bay(b,FRONT,t=0.5,w=3.0,depth=1.0,h0=3.4,h1=EAVE)

finish(b,EAVE,TOTAL,['Arts&Crafts 2.5st brick base/cedar shingle/half-timber gables, hip+gable roofs, east front central hip porch flanked slanted+curved 2st bays, full front porch; photos context+1905 construction NW','Queue footprint 300m2 height 7.125089168548584 floors 1 score 75.6 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.125089168548584')
