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
 {'gersId':'d75459a0-9047-40ce-b76c-5c8e0105b541','version':1,
  'outline':[[-122.6947968,45.5198962],[-122.6947469,45.5199821],[-122.6948902,45.5200229],[-122.6949416,45.5199342],[-122.6949131,45.5199261],[-122.6949356,45.5198871],[-122.694837,45.519859],[-122.6948128,45.5199008],[-122.6947968,45.5198962]]},
]
footprints.use(FOOTPRINTS, name='Reed, Rosamond Coursen and Walter R., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000288'; AZ=135
# Reed, Rosamond Coursen and Walter R., House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne duplex 2st weatherboard, twin front gables sunburst, steep truncated hip behind, north Main facade, recessed porch battered columns, angled corner bay, shingle bands; photos N
# Footprint rooted: queue area 167m2 height 4.3 floors 2 score 75.1 front edge 1 (normal 90deg) GERS d75459a0-9047-40ce-b76c-5c8e0105b541
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.0; TOTAL=10.6; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-0.24,1.76,11.62,14.64,EAVE,TOTAL,over=0.38,yaw=-0.384,ridge_frac=0.38)  # hip roof longest-edge axis -22deg
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=10.3m floor0
panels(b,0,3,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=10.3m floor1
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 1 L=12.1m floor0
panels(b,1,3,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=12.1m floor1
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=10.6m floor0
panels(b,2,3,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=10.6m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.7m floor0
panels(b,4,1,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.7m floor1
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=8.3m floor0
panels(b,5,2,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=8.3m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=5.0m floor0
panels(b,6,1,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=5.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.64,3.86,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.86,4.69,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,7.00,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,3.15,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,4.06,6.10,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,7.35,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,7.35,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
# Independent review (tranche18, separate agent, did not sculpt): twin front gables and recessed porch flattened; both front gablets + columned porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
gablet(b,FRONT,t=0.25,w=3.0,h0=5.2,h=TOTAL-0.3); gablet(b,FRONT,t=0.75,w=3.0,h0=5.2,h=TOTAL-0.3); porch_cols(b,FRONT,width_frac=0.6,h=3.25,depth=2.2,ncols=5)

finish(b,EAVE,TOTAL,['Queen Anne duplex 2st weatherboard, twin front gables sunburst, steep truncated hip behind, north Main facade, recessed porch battered columns, angled corner bay, shingle bands; photos N','Queue footprint 167m2 height 4.3 floors 2 score 75.1 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 4.3')
