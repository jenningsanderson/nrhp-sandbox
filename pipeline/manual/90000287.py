import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000287'; AZ=135
# Stettler, Frank C., House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Arts&Crafts 2.5st 40x47ft stucco/cedar siding, side-gable front, parallel rear gables, north Lovejoy front, gabled portico, long shed dormer, end chimneys; photos NW/N
# Footprint rooted: queue area 258m2 height 8.1 floors 2 score 76.0 front edge 5 (normal 90deg) GERS 57775086-3672-4f79-8b9a-f2be72b4cd0c
# HELD: Footprint 258m2/17.5x20.1m vs 40x47ft (175m2) house +portico/porte-cochere; oversize merges extra mass, needs rematch
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=9.8; FRONT=5
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.36,-0.50,17.17,15.43,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.482)  # gable ridge -85deg
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=8.9m floor0
panels(b,0,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=8.9m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=6.1m floor0
panels(b,2,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=6.1m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=4.9m floor0
panels(b,3,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=4.9m floor1
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=0,doors=None)  # edge 5 L=5.2m floor0
panels(b,5,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=5.2m floor1
panels(b,7,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=4.0m floor0
panels(b,7,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=4.0m floor1
panels(b,8,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=4.2m floor0
panels(b,8,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=4.2m floor1
panels(b,9,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=3.2m floor0
panels(b,9,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=3.2m floor1
panels(b,10,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=4.3m floor0
panels(b,10,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=4.3m floor1
panels(b,12,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=9.7m floor0
panels(b,12,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=9.7m floor1
panels(b,13,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=5.5m floor0
panels(b,13,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=5.5m floor1
panels(b,15,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 15 L=2.8m floor0
panels(b,15,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 15 L=2.8m floor1
panels(b,17,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 17 L=5.2m floor0
panels(b,17,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 17 L=5.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,-1.6); b.box('wall',_x,_y,6.95,8.15,min(L*0.62,8.0),1.7,yaw=fyaw)  # long shed/hip dormer
_x,_y=_fp(0.5,-0.68); b.box('glass',_x,_y,7.25,7.90,min(L*0.54,7.0),0.16,yaw=fyaw)
_x,_y=_fp(0.5,-1.6); b.box('roof',_x,_y,8.15,8.38,min(L*0.68,8.6),2.1,yaw=fyaw)
b.chimney(-0.81-b.cx,4.49-b.cy,10.65)  # chimney 1 on ridge
b.chimney(0.08-b.cx,-5.48-b.cy,10.65)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): held: gabled portico absent; columned portico + front gablet added, hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=1.0,h=3.6,depth=2.2,ncols=4); gablet(b,FRONT,t=0.5,w=2.8,h0=4.6,h=TOTAL-0.6)

finish(b,EAVE,TOTAL,['Arts&Crafts 2.5st 40x47ft stucco/cedar siding, side-gable front, parallel rear gables, north Lovejoy front, gabled portico, long shed dormer, end chimneys; photos NW/N','Queue footprint 258m2 height 8.1 floors 2 score 76.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 258m2/17.5x20.1m vs 40x47ft (175m2) house +portico/porte-cochere; oversize merges extra mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 8.1')
