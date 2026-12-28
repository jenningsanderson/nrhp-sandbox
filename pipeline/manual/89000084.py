import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000084'; AZ=135
# Krouse, Nettie, Fourplex, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Craftsman fourplex 2.5st U-plan, low hip, 3 hip dormers, full front porch square columns, 4 center doors, tripartite windows, 2 brick chimneys; photos N+E
# Footprint rooted: queue area 230m2 height 10.6 floors 2 score 76.0 front edge 1 (normal 90deg) GERS 7f050316-3c3a-450f-801c-f079ca0af7ed
# HELD: Footprint is full 18.1x12.6m rectangle filling documented U-plan courtyard; modelled on footprint, needs rematch
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.6; TOTAL=9.2; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-1.25,1.82,17.40,12.12,EAVE,TOTAL,over=0.38,yaw=1.566,ridge_frac=0.5)  # hip roof longest-edge axis 90deg
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=18.1m floor0
panels(b,0,5,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=18.1m floor1
panels(b,1,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=[0, 1, 2, 3])  # edge 1 L=12.6m floor0
panels(b,1,4,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=12.6m floor1
panels(b,2,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=18.1m floor0
panels(b,2,5,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=18.1m floor1
panels(b,3,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=12.6m floor0
panels(b,3,4,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=12.6m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.25,-1.1); dormer(b,_x,_y,6.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.50,-1.1); dormer(b,_x,_y,6.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
_x,_y=_fp(0.75,-1.1); dormer(b,_x,_y,6.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 3
b.chimney(-1.28-b.cx,-3.26-b.cy,10.05)  # chimney 1 on ridge
b.chimney(-1.23-b.cx,6.89-b.cy,10.05)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): held: full front porch with square columns missing; full-width columned porch added, U-plan footprint hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.96,h=3.15,depth=2.4,ncols=6)

finish(b,EAVE,TOTAL,['Craftsman fourplex 2.5st U-plan, low hip, 3 hip dormers, full front porch square columns, 4 center doors, tripartite windows, 2 brick chimneys; photos N+E','Queue footprint 230m2 height 10.6 floors 2 score 76.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint is full 18.1x12.6m rectangle filling documented U-plan courtyard; modelled on footprint, needs rematch',mismatch='footprint-fills-u-courtyard',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 10.6')
