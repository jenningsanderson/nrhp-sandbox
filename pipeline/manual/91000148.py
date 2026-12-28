#!/usr/bin/env python3
# 91000148 Grant, Henry M., House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Queen Anne wood shingle, irregular roofline, corbelled chimney, wrap porch/veranda north front, bracketed eaves, varied siding, stained glass; photos historic distant views + text
# Footprint-rooted on Overture GERS cb1eef5a-dfbe-4f86-b45c-9e6c8a980525 (queue area 259 m2, height 3.1, floors 1, score 74.3).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000148'; AZ=0; EAVE=7.0; TOTAL=10.4; FRONT=6
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.34, 0.32, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.00; bcy=-2.79; EDGE_DIR=[-0.999,-0.040]; NORM=[-0.040,0.999]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,5,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 0 L=15.2m floor0
panels(b,0,5,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 0 L=15.2m floor1
panels(b,6,3,0.9,2.8,w=0.95,arch=False,door_at=1)  # edge 6 L=9.2m floor0
panels(b,6,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 6 L=9.2m floor1
panels(b,9,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 9 L=4.1m floor0
panels(b,9,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 9 L=4.1m floor1
panels(b,11,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 11 L=7.7m floor0
panels(b,11,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 11 L=7.7m floor1
panels(b,13,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 13 L=7.6m floor0
panels(b,13,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 13 L=7.6m floor1
panels(b,14,4,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 14 L=12.1m floor0
panels(b,14,4,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 14 L=12.1m floor1
b.porch(FRONT,width_frac=0.8,h=3.0,depth=1.9)
dormer(b,1.32,4.43,8.02,w=1.5,d=1.35,h=1.25,yaw=-3.102)
dormer(b,-1.89,4.31,8.02,w=1.5,d=1.35,h=1.25,yaw=-3.102)
b.chimney(0.44,-3.66,TOTAL+0.75)
# render1 fix: render1: dormers tiny/buried in irregular roof; enlarged/seated

# Independent review fix: DEMOTED: footprint 259m2/12x21m contradicts 32x46ft (137m2) main mass and Overture height 3.1m/1 floor; wrap porch, pedimented gables and enlarged dormers added but held for rematch
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.85,h=3.0,depth=2.1,ncols=6)
gablet(b,FRONT,t=0.5,w=4.2,h0=EAVE-1.8,h=TOTAL+0.4)
band2(b,3.35,3.7,'accent',0.16)
dormer(b,1.32,4.43,7.57,w=2.1,d=1.65,h=1.7,yaw=-3.102)  # enlarged dormer (was buried)
dormer(b,-1.89,4.31,7.57,w=2.1,d=1.65,h=1.7,yaw=-3.102)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.44),b.cy+(-3.66),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Queen Anne wood shingle, irregular roofline, corbelled chimney, wrap porch/veranda north front, bracketed eaves, varied siding, stained glass; photos historic distant views + text','Queue footprint 259m2 height 3.1 floors 1 score 74.3 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 259m2/12x21m oversize vs 32x46ft main mass (137m2), Overture height 3.1m/1 floor; modelled on footprint, needs rematch (independent review demotion)',mismatch='footprint-oversize-merged',az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
