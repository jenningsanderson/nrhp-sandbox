import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='05000574'; AZ=95
# Pfunder, Louis, House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Craftsman foursquare 1906 Schacht, 2.5st wood shingle square plan concrete, hipped roof wide eaves scroll rafters, east entry hip porch scroll brackets offset south Dutch door green bubble sidelight Povey glass, 4 2nd windows diamond lights, hip dormers all facades front 4-part casement, north wraparound porch NW 2st bay. Photos east porch/dormer/eaves
b=B(REF,wall=(0.74, 0.66, 0.56),roof=(0.42, 0.39, 0.36),trim=(0.92, 0.89, 0.83),accent=(0.25, 0.3, 0.28))
EAVE=6.8; TOTAL=9.8; FRONT=9  # front edge outward normal [0.95, -0.31], L=7.7m
b.walls(EAVE,mat='wall')
hip_prism(b,-3.23,-0.61,16.48,12.92,EAVE,TOTAL,over=0.4,yaw=-0.344,ridge_frac=0.45)
panels(b,0,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=4.6m floor0
panels(b,0,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 0 L=4.6m floor1
panels(b,2,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=7.8m floor0
panels(b,2,2,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 2 L=7.8m floor1
panels(b,3,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=10.3m floor0
panels(b,3,3,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 3 L=10.3m floor1
panels(b,4,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=4.5m floor0
panels(b,4,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 4 L=4.5m floor1
panels(b,5,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=6.0m floor0
panels(b,5,2,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 5 L=6.0m floor1
panels(b,6,5,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=17.1m floor0
panels(b,6,5,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 6 L=17.1m floor1
panels(b,7,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=2.9m floor0
panels(b,7,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 7 L=2.9m floor1
panels(b,8,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 8 L=3.5m floor0
panels(b,8,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 8 L=3.5m floor1
panels(b,9,4,0.85,2.35,w=1.00,arch=False,door_at=2)  # edge 9 L=7.7m floor0
panels(b,9,4,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 9 L=7.7m floor1
panels(b,11,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 11 L=5.9m floor0
panels(b,11,2,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 11 L=5.9m floor1
panels(b,12,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 12 L=2.6m floor0
panels(b,12,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 12 L=2.6m floor1
b.porch(FRONT,width_frac=0.62,h=3.4,depth=2.2)  # east entry/wrap porch approx
dormer(b,b.cx+5.2,b.cy,7.9,w=2.6,d=1.7,h=1.8,yaw=-1.57); dormer(b,b.cx,b.cy+5.0,7.9,w=2.2,d=1.6,h=1.7,yaw=0)  # hip dormers E/N
b.chimney(-3,-2,10.6)
# Independent review fix (tranche17): DEMOTED by reviewer: footprint 273m2/21.1x16.6m elongated vs roughly square foursquare, 2,770 sq ft over two full floors (~129m2 plan) plus porches; merges NW garage/patio or adjacent mass, needs rematch/split. Hip dormers/porch columns added on footprint.
porch_cols(b,FRONT,width_frac=0.62,h=3.4,depth=2.2,ncols=3); bay(b,FRONT,t=0.85,w=2.8,depth=0.9,h0=0.3,h1=6.6); gablet(b,FRONT,t=0.5,w=2.6,h0=6.2,h=9.6)
finish(b,EAVE,TOTAL,['Craftsman foursquare 1906 Schacht, 2.5st wood shingle square plan concrete, hipped roof wide eaves scroll rafters, east entry hip porch scroll brackets offset south Dutch door green bubble sidelight Povey glass, 4 2nd windows diamond lights, hip dormers all facades front 4-part casement, north wraparound porch NW 2st bay. Photos east porch/dormer/eaves', 'Queue footprint 273m2 height 3.1 floors 1 score 76.7 front edge 9 extents 21.1x16.6m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 273m2/21.1x16.6m elongated vs roughly square foursquare (2770sqft/2 floors, ~129m2 plan + porches); merges NW garage/patio or adjacent mass, needs rematch/split (demoted by independent reviewer)',mismatch='footprint-oversize-merged',az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
