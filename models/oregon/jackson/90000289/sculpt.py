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
 {'gersId':'0f588827-f579-44b2-8108-1b4166e6d4ae','version':3,
  'outline':[[-122.7174917,42.1972133],[-122.7173912,42.1971905],[-122.7173736,42.1972329],[-122.7171751,42.1971877],[-122.7171385,42.1972761],[-122.7174253,42.1973413],[-122.7174418,42.1973014],[-122.7174688,42.1973075],[-122.7174831,42.197273],[-122.7174684,42.1972696],[-122.7174917,42.1972133]]},
]
footprints.use(FOOTPRINTS, name='Grainger, G. M. and Kate, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000289'; AZ=45
# Grainger, G. M. and Kate, House, Ashland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Eclectic 2st 30x50ft channel siding, steep intersecting hips, 2st turret bay facade, curved wrap veranda south, stickwork frieze, rear additions/garage; photos SE/S
# Footprint rooted: queue area 308m2 height 5.474942207336426 floors None score 75.6 front edge 3 (normal 0deg) GERS 0f588827-f579-44b2-8108-1b4166e6d4ae
# HELD: Footprint 308m2/29.1x17m vs 30x50ft (139m2) main house; merges rear additions/storage/garage mass, needs rematch
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.6; TOTAL=9.6; FRONT=3
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,6.03,-0.97,26.00,14.53,EAVE,TOTAL,over=0.38,yaw=-0.296,ridge_frac=0.38)  # hip roof longest-edge axis -17deg
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=8.7m floor0
panels(b,0,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=8.7m floor1
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=4.9m floor0
panels(b,1,1,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=4.9m floor1
panels(b,2,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=17.1m floor0
panels(b,2,5,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=17.1m floor1
panels(b,3,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 3 L=10.2m floor0
panels(b,3,3,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=10.2m floor1
panels(b,4,7,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=24.7m floor0
panels(b,4,7,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=24.7m floor1
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=4.6m floor0
panels(b,5,1,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=4.6m floor1
panels(b,7,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=4.0m floor0
panels(b,7,1,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=4.0m floor1
panels(b,9,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=6.5m floor0
panels(b,9,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=6.5m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.55,0,6.60,mat='wall',n=12)  # round/polygonal bay
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,1.1,2.97,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,3.83,5.70,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,0.55); cone(b,_x,_y,1.8,6.60,9.60,mat='roof',n=12)  # bay cap
b.chimney(-1.23-b.cx,1.24-b.cy,10.45)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): held: curved wrap veranda and turret bay weak; full columned veranda + projecting bay added, hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.92,h=3.3,depth=2.4,ncols=6); bay(b,FRONT,t=0.78,w=3.0,depth=1.1,h0=0.3,h1=EAVE)

finish(b,EAVE,TOTAL,['Eclectic 2st 30x50ft channel siding, steep intersecting hips, 2st turret bay facade, curved wrap veranda south, stickwork frieze, rear additions/garage; photos SE/S','Queue footprint 308m2 height 5.474942207336426 floors None score 75.6 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 308m2/29.1x17m vs 30x50ft (139m2) main house; merges rear additions/storage/garage mass, needs rematch',mismatch='footprint-merged-additions',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 5.474942207336426')
