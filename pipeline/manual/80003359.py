import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='80003359'; AZ=35
# Buehner, Philip, House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Colonial Revival Buehner House, large 40x80ft 2.5st wood frame clapboard low hip composition attic, brick foundation concrete water table, west front 5 bays 2st portico paired fluted Corinthian columns deck balustrade, 4 pedimented dormers round-arch casements, modillion cornice corner pilasters paired 1/1, broken pediment door tripartite stained glass, south pergola porch exterior brick chimney. Photos west portico/dormers, south/east hip/chimneys
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.42, 0.39, 0.36),trim=(0.96, 0.94, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=7.6; TOTAL=10.4; FRONT=3  # front edge outward normal [-1.0, 0.01], L=18.2m
b.walls(EAVE,mat='wall')
hip_prism(b,-4.36,3.27,20.09,10.44,EAVE,TOTAL,over=0.4,yaw=3.136,ridge_frac=0.45)
panels(b,0,4,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 0 L=15.3m floor0
panels(b,0,4,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 0 L=15.3m floor1
panels(b,1,1,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 1 L=3.2m floor0
panels(b,1,1,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 1 L=3.2m floor1
panels(b,2,10,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 2 L=40.1m floor0
panels(b,2,10,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 2 L=40.1m floor1
panels(b,3,5,0.85,2.75,w=1.00,arch=False,door_at=2)  # edge 3 L=18.2m floor0
panels(b,3,5,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 3 L=18.2m floor1
panels(b,4,2,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 4 L=8.9m floor0
panels(b,4,2,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 4 L=8.9m floor1
panels(b,5,1,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 5 L=2.7m floor0
panels(b,5,1,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 5 L=2.7m floor1
panels(b,6,6,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 6 L=24.2m floor0
panels(b,6,6,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 6 L=24.2m floor1
panels(b,7,1,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 7 L=2.3m floor0
panels(b,7,1,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 7 L=2.3m floor1
panels(b,8,2,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 8 L=7.0m floor0
panels(b,8,2,4.35,6.25,w=1.00,arch=False,door_at=None)  # edge 8 L=7.0m floor1
band(b,7.1,7.6,'trim',0.16)  # modillion cornice
a,c=b.edges()[FRONT]; n,L=b.outward(a,c)
for t in (0.38,0.44,0.56,0.62): b.box('trim',a[0]+(c[0]-a[0])*t+n[0]*2.2,a[1]+(c[1]-a[1])*t+n[1]*2.2,0,7.4,0.35,0.35)  # paired Corinthian portico columns
b.box('trim',a[0]+(c[0]-a[0])*0.5+n[0]*1.1,a[1]+(c[1]-a[1])*0.5+n[1]*1.1,7.4,7.8,L*0.34,2.4)  # portico deck/entablature approx
dormer(b,b.cx-6,b.cy+3,8.2,w=1.7,d=1.4,h=1.7,yaw=0); dormer(b,b.cx-6,b.cy-3,8.2,w=1.7,d=1.4,h=1.7,yaw=3.14)  # pedimented dormers approx
b.chimney(4,-5,11.4)  # south exterior chimney approx
# Independent review fix (tranche17): hip prism covered only part of the 802m2 merged footprint leaving hollow walls; ear-clipped cap at eave and strengthened portico/dormers. Still held.
cap(b,EAVE-0.1); porch_cols(b,FRONT,width_frac=0.34,h=7.4,depth=2.4,ncols=4); gablet(b,FRONT,t=0.3,w=2.0,h0=7.2,h=10.2); gablet(b,FRONT,t=0.7,w=2.0,h0=7.2,h=10.2)
finish(b,EAVE,TOTAL,['Colonial Revival Buehner House, large 40x80ft 2.5st wood frame clapboard low hip composition attic, brick foundation concrete water table, west front 5 bays 2st portico paired fluted Corinthian columns deck balustrade, 4 pedimented dormers round-arch casements, modillion cornice corner pilasters paired 1/1, broken pediment door tripartite stained glass, south pergola porch exterior brick chimney. Photos west portico/dormers, south/east hip/chimneys', 'Queue footprint Nonem2 height None floors 1 score 76.3 front edge 3 extents 40.2x20.9m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 802m2/40.3x21.1m far oversize vs 40x80ft (297m2) house; merges seminary-era buildings behind/north, needs rematch/split',mismatch='footprint-oversize-merged',az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
