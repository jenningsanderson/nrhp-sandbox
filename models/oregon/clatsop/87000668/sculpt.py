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
 {'gersId':'786f8556-425e-4e6b-b0db-a3d809af7305','version':2,
  'outline':[[-123.8305367,46.1864667],[-123.8307838,46.1864709],[-123.8307887,46.1863335],[-123.8306125,46.1863305],[-123.8306117,46.1863552],[-123.8305407,46.186354],[-123.8305367,46.1864667]]},
]
footprints.use(FOOTPRINTS, name='Fisher, Ferdinand, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000668'; AZ=225
# Fisher, Ferdinand, House, Astoria - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): High Victorian Italianate 2st+attic 45x60ft bevel siding, low hip, west front two slanted 2st bays flanking entry porch, bracketed entablature, 3 brick chimneys; photos W/N
# Footprint rooted: queue area 276m2 height 6.902159690856934 floors None score 75.0 front edge 1 (normal 180deg) GERS 786f8556-425e-4e6b-b0db-a3d809af7305
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.2; TOTAL=9.8; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-2.51,0.37,18.29,14.59,EAVE,TOTAL,over=0.38,yaw=-0.024,ridge_frac=0.5)  # hip roof longest-edge axis -1deg
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=19.0m floor0
panels(b,0,5,4.45,6.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=19.0m floor1
panels(b,1,4,0.85,2.55,w=1.05,arch=False,door_at=2,doors=None)  # edge 1 L=15.2m floor0
panels(b,1,4,4.45,6.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=15.2m floor1
panels(b,2,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=13.6m floor0
panels(b,2,4,4.45,6.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=13.6m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=2.7m floor0
panels(b,3,1,4.45,6.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=2.7m floor1
panels(b,4,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=5.5m floor0
panels(b,4,2,4.45,6.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=5.5m floor1
panels(b,5,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=12.5m floor0
panels(b,5,3,4.45,6.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=12.5m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,6.75,7.02,'trim',0.10)  # cornice/stringcourse
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.22,0.55); prism(b,_x,_y,1.45,0,7.20,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.22,1.85); b.box('glass',_x,_y,1.05,3.24,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.22,1.85); b.box('glass',_x,_y,4.18,6.30,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.78,0.55); prism(b,_x,_y,1.45,0,7.20,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.78,1.85); b.box('glass',_x,_y,1.05,3.24,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.78,1.85); b.box('glass',_x,_y,4.18,6.30,1.0,0.18,yaw=fyaw)
b.chimney(-7.85-b.cx,0.50-b.cy,10.65)  # chimney 1 on ridge
b.chimney(2.82-b.cx,0.24-b.cy,10.65)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): two slanted two-storey bays flanking entry porch missing; both bays + entry porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
bay(b,FRONT,t=0.15,w=3.0,depth=1.05,h0=0.3,h1=EAVE); bay(b,FRONT,t=0.85,w=3.0,depth=1.05,h0=0.3,h1=EAVE); porch_cols(b,FRONT,width_frac=0.4,h=3.3,depth=2.15,ncols=4)

finish(b,EAVE,TOTAL,['High Victorian Italianate 2st+attic 45x60ft bevel siding, low hip, west front two slanted 2st bays flanking entry porch, bracketed entablature, 3 brick chimneys; photos W/N','Queue footprint 276m2 height 6.902159690856934 floors None score 75.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.902159690856934')
