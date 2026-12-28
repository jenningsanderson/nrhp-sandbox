#!/usr/bin/env python3
# 91000145 Murphy, Paul C., House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Arts&Crafts stucco 50x26ft, steep multi-gable jerkinhead main elevation, small gabled dormers front/rear, multi-light casements, glassed east porch; photo front elevation camera south
# Footprint-rooted on Overture GERS c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7 (queue area 279 m2, height 6.4, floors None, score 74.1).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000145'; AZ=0; EAVE=6.8; TOTAL=11.2; FRONT=3
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.33, 0.31, 0.29),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=4.47; bcy=2.48; EDGE_DIR=[-0.964,-0.264]; NORM=[-0.264,0.964]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,1,7,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 1 L=21.4m floor0
panels(b,1,7,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 1 L=21.4m floor1
panels(b,2,3,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 2 L=10.7m floor0
panels(b,2,3,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 2 L=10.7m floor1
panels(b,3,7,0.9,2.7,w=0.95,arch=True,door_at=3)  # edge 3 L=22.3m floor0
panels(b,3,7,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 3 L=22.3m floor1
panels(b,4,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 4 L=4.3m floor0
panels(b,4,1,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 4 L=4.3m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 5 L=4.6m floor0
panels(b,5,1,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 5 L=4.6m floor1
panels(b,6,3,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 6 L=7.8m floor0
panels(b,6,3,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 6 L=7.8m floor1
panels(b,7,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 7 L=5.5m floor0
panels(b,7,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 7 L=5.5m floor1
b.porch(FRONT,width_frac=0.25,h=2.9,depth=1.9)
dormer(b,6.49,7.32,8.12,w=1.4,d=1.35,h=1.25,yaw=-2.874)
dormer(b,0.26,5.61,8.12,w=1.4,d=1.35,h=1.25,yaw=-2.874)
b.chimney(4.23,1.80,TOTAL+0.75)
# render1 fix: render1: steep jerkinhead read shallow over held oversize footprint; ridge raised, dormers enlarged

# Independent review fix: held jerkinhead multi-gable roof read as low fan; steep front jerkinhead gablet, enlarged gabled dormers and glassed porch added (still held)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=5.4,h0=EAVE-2.6,h=TOTAL+1.1)
bay(b,FRONT,t=0.82,w=3.2,depth=1.0,h0=0.3,h1=3.2)
dormer(b,6.49,7.32,7.67,w=2.1,d=1.65,h=1.7,yaw=-2.874)  # enlarged dormer (was buried)
dormer(b,0.26,5.61,7.67,w=2.1,d=1.65,h=1.7,yaw=-2.874)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(4.23),b.cy+(1.80),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Arts&Crafts stucco 50x26ft, steep multi-gable jerkinhead main elevation, small gabled dormers front/rear, multi-light casements, glassed east porch; photo front elevation camera south','Queue footprint 279m2 height 6.4 floors None score 74.1 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 279m2/28x19m oversize vs 50x26ft house (121m2); merges garage/terraces/extra mass, modelled on footprint, needs rematch',mismatch='footprint-oversize-merged',az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
