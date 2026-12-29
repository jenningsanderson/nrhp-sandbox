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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='98000626'; AZ=135
# Whited, Harry L., House, Ashland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne cottage 1.5st L 30x32ft, front-gable+jerkin wing, shiplap, north front, veranda octagonal tent belvedere, cutaway bay, eyebrow dormer
# Footprint rooted: queue area 134m2 height 7.36592960357666 floors None score 76.1 front edge 2 (normal 90deg) GERS ebb37530-4bac-4d58-a32b-2ad9db0234a5
# HELD: Footprint 134m2 full rectangle 13.2x10.1m vs 30x32ft (89m2) house+veranda/bay; oversize rectangle merges rear ell/shed/yard, needs rematch
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.35, 0.3, 0.26),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=4.1; TOTAL=7.9; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,1.02,1.31,12.49,9.47,EAVE,TOTAL,axis='x',over=0.38,yaw=0.256)  # main gable longest-edge axis 15deg
gable_prism(b,1.02,1.31,5.24,5.84,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=1.827)  # cross gable
panels(b,0,4,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=13.2m floor0
panels(b,0,4,2.90,3.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=13.2m floor1
panels(b,1,3,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.1m floor0
panels(b,1,3,2.90,3.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.1m floor1
panels(b,2,4,0.85,1.85,w=1.05,arch=False,door_at=2,doors=None)  # edge 2 L=13.3m floor0
panels(b,2,4,2.90,3.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=13.3m floor1
panels(b,3,3,0.85,1.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=10.1m floor0
panels(b,3,3,2.90,3.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=10.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,4.10,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,1.84,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,2.38,3.20,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.18,1.5); prism(b,_x,_y,1.35,0,2.9,mat='trim',n=8)  # veranda gazebo/belvedere
_x,_y=_fp(0.18,1.5); cone(b,_x,_y,1.65,2.9,4.6,mat='roof',n=8)  # tent roof
b.chimney(-2.58-b.cx,0.37-b.cy,8.75)  # chimney 1 on ridge
b.chimney(4.62-b.cx,2.25-b.cy,8.75)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): held: veranda belvedere absent; columned veranda + belvedere added, footprint hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.82,h=3.1,depth=2.3,ncols=5); _x,_y=_fp(0.78,1.2); belvedere(b,_x,_y,w=2.2,d=2.2,h0=3.1,h=4.6)

finish(b,EAVE,TOTAL,['Queen Anne cottage 1.5st L 30x32ft, front-gable+jerkin wing, shiplap, north front, veranda octagonal tent belvedere, cutaway bay, eyebrow dormer','Queue footprint 134m2 height 7.36592960357666 floors None score 76.1 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 134m2 full rectangle 13.2x10.1m vs 30x32ft (89m2) house+veranda/bay; oversize rectangle merges rear ell/shed/yard, needs rematch',mismatch='footprint-oversize-rectangle',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.36592960357666')
