#!/usr/bin/env python3
# 88001312 Young, John Eben, House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Colonial Revival frame 40x34ft, intersecting hip roof 4 dormers (west facade gambrel dormer), 2 corbelled brick chimneys, patterned frieze; photo west facade
# Footprint-rooted on Overture GERS 4d44339d-72c1-456f-9e03-01c4980e1864 (queue area 184 m2, height 9.0, floors 2, score 73.7).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='88001312'; AZ=270; EAVE=7.0; TOTAL=11.0; FRONT=2
b=B(REF,wall=(0.85, 0.82, 0.75),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.73; bcy=1.04; EDGE_DIR=[-0.006,-1.000]; NORM=[-1.000,0.006]
hip_prism(b,bcx,bcy,10.7,17.2,EAVE,TOTAL,over=0.45,yaw=-1.577,ridge_frac=0.45)
panels(b,0,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=10.5m floor0
panels(b,0,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=10.5m floor1
panels(b,1,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=17.1m floor0
panels(b,1,6,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=17.1m floor1
panels(b,2,3,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 2 L=10.7m floor0
panels(b,2,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=10.7m floor1
panels(b,3,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=17.2m floor0
panels(b,3,6,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=17.2m floor1
b.porch(FRONT,width_frac=0.3,h=2.8,depth=1.9)
dormer(b,-7.58,2.36,8.20,w=1.5,d=1.35,h=1.25,yaw=-1.577)
dormer(b,-7.60,-0.22,8.20,w=1.5,d=1.35,h=1.25,yaw=-1.577)
b.chimney(-0.00,0.97,TOTAL+0.75)
b.chimney(-0.01,-1.00,TOTAL+0.75)
# render1 fix: render1: hip shallow, dormers buried; ridge raised, dormers enlarged

# Independent review fix: DEMOTED: footprint 184m2/17.2x10.7m contradicts 40x34ft (126m2) house; gambrel west dormer enlarged, porch columns and corbelled chimneys added but held for rematch
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.4,h=2.8,depth=1.9,ncols=4)
band2(b,EAVE-0.55,EAVE-0.15,'trim',0.22)
dormer(b,-7.58,2.36,7.75,w=2.1,d=1.65,h=1.7,yaw=-1.577)  # enlarged dormer (was buried)
dormer(b,-7.60,-0.22,7.75,w=2.1,d=1.65,h=1.7,yaw=-1.577)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-0.00),b.cy+(0.97),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(-0.01),b.cy+(-1.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival frame 40x34ft, intersecting hip roof 4 dormers (west facade gambrel dormer), 2 corbelled brick chimneys, patterned frieze; photo west facade','Queue footprint 184m2 height 9.0 floors 2 score 73.7 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 184m2/17.2x10.7m oversize vs 40x34ft house (126m2); modelled on footprint, needs rematch (independent review demotion)',mismatch='footprint-oversize-merged',az=305,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
