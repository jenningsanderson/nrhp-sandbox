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
 {'gersId':'8e750579-7955-4e77-a8a2-eb026fda522d','version':1,
  'outline':[[-122.6996947,45.5256513],[-122.6997009,45.5257877],[-122.6998348,45.5257847],[-122.6998357,45.5258044],[-122.6999301,45.5258023],[-122.699923,45.525647],[-122.6998442,45.5256487],[-122.6998432,45.5256278],[-122.6997712,45.5256294],[-122.6997721,45.5256495],[-122.6996947,45.5256513]]},
]
footprints.use(FOOTPRINTS, name='Adams, Charles F., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000513'; AZ=315
# Adams, Charles F., House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Georgian Revival brick 2.5st ~54x50ft, wide hip roof classical cornice, south facade Ionic hip portico, brick quoins, bay west, dormers, 2 chimneys; photos W+S/S+E 1924
# Footprint rooted: queue area 299m2 height 8.3 floors 2 score 75.1 front edge 5 (normal -90deg) GERS 8e750579-7955-4e77-a8a2-eb026fda522d
b=B(REF,wall=(0.52, 0.3, 0.22),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.0; TOTAL=10.4; FRONT=5
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-0.61,2.01,18.72,17.10,EAVE,TOTAL,over=0.38,yaw=-1.539,ridge_frac=0.5)  # hip roof longest-edge axis -88deg
panels(b,0,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=15.1m floor0
panels(b,0,4,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=15.1m floor1
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.4m floor0
panels(b,1,3,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.4m floor1
panels(b,3,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=7.4m floor0
panels(b,3,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=7.4m floor1
panels(b,4,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=17.2m floor0
panels(b,4,5,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=17.2m floor1
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 5 L=6.1m floor0
panels(b,5,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=6.1m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=5.6m floor0
panels(b,7,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=5.6m floor1
panels(b,9,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=6.0m floor0
panels(b,9,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=6.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.34,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,7.00,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,3.15,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,4.06,6.10,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,7.35,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,7.35,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(-0.79-b.cx,7.47-b.cy,11.25)  # chimney 1 on ridge
b.chimney(-0.44-b.cx,-3.45-b.cy,11.25)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): Ionic hip portico token-sized; two-storey columned portico + classical cornice band added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=1.25,h=6.0,depth=2.65,ncols=4); band2(b,EAVE-0.5,EAVE,'trim',0.18)

finish(b,EAVE,TOTAL,['Georgian Revival brick 2.5st ~54x50ft, wide hip roof classical cornice, south facade Ionic hip portico, brick quoins, bay west, dormers, 2 chimneys; photos W+S/S+E 1924','Queue footprint 299m2 height 8.3 floors 2 score 75.1 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 8.3')
