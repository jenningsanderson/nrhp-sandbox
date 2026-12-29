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
REF='82001506'; AZ=45
# Nininger, Amos and Vera, House, Ashland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Tudor Bungalow concrete block 1.5st 30x50ft incl veranda, longitudinal gable+cross gables, double-tier wrap veranda NE block piers, half-timber stucco gables, 3 chimneys; photos historic/E
# Footprint rooted: queue area 186m2 height 7.015679836273193 floors None score 75.1 front edge 0 (normal 0deg) GERS d22edcda-a2e0-49b5-b1ed-529476b79e7c
# HELD: Footprint 186m2 rectangle 18.3x10.1m vs documented 30x50ft (139m2) incl veranda; oversize merges outbuilding/yard mass, needs rematch
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.25, 0.23, 0.22),trim=(0.42, 0.34, 0.26),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=4.6; TOTAL=7.8; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.40,2.05,17.63,9.70,EAVE,TOTAL,axis='x',over=0.38,yaw=1.259)  # gable ridge 72deg
panels(b,0,5,0.85,2.00,w=1.05,arch=False,door_at=2,doors=None)  # edge 0 L=18.3m floor0
panels(b,0,5,3.15,4.30,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=18.3m floor1
panels(b,1,3,0.85,2.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.1m floor0
panels(b,1,3,3.15,4.30,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.1m floor1
panels(b,2,5,0.85,2.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=18.3m floor0
panels(b,2,5,3.15,4.30,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=18.3m floor1
panels(b,3,3,0.85,2.00,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=10.1m floor0
panels(b,3,3,3.15,4.30,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=10.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.8,h=2.21,depth=2.0)  # lower porch tier
_x,_y=_fp(0.5,1.0); b.box('roof',_x,_y,2.39,2.64,L*0.8,2.0,yaw=fyaw)  # upper balcony deck
for _t in (0.14,0.5,0.86):
 _x,_y=_fp(_t,1.85); b.box('trim',_x,_y,2.39,4.30,0.18,0.18)  # balcony posts
b.chimney(-1.98-b.cx,-2.84-b.cy,8.65)  # chimney 1 on ridge
b.chimney(1.18-b.cx,6.95-b.cy,8.65)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): held: double-tier wrap veranda absent; two-tier columned veranda added, hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.86,h=3.0,depth=2.35,ncols=7); porch_cols(b,FRONT,width_frac=0.86,h=5.65,depth=1.85,ncols=7)

finish(b,EAVE,TOTAL,['Tudor Bungalow concrete block 1.5st 30x50ft incl veranda, longitudinal gable+cross gables, double-tier wrap veranda NE block piers, half-timber stucco gables, 3 chimneys; photos historic/E','Queue footprint 186m2 height 7.015679836273193 floors None score 75.1 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 186m2 rectangle 18.3x10.1m vs documented 30x50ft (139m2) incl veranda; oversize merges outbuilding/yard mass, needs rematch',mismatch='footprint-oversize-rectangle',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.015679836273193')
