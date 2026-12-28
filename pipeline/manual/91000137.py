#!/usr/bin/env python3
# 91000137 Giesy--Failing House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st English Cottage brick 1st stucco 2nd, double-gable bellcast roof intersecting east front gable, shed dormers multi-light casements, hooded stained-glass entrance canopy east, balconies; photo east front. Footprint 400m2 sprawling vs house+terraces - see held check
# Footprint-rooted on Overture GERS 6869fe23-6b15-4d1e-b305-364c193cc6f4 (queue area 400 m2, height 3.580477714538574, floors 2, score 74.5).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000137'; AZ=90; EAVE=6.6; TOTAL=9.8; FRONT=16
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.33, 0.31, 0.29),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
band(b,3.3,3.6,'trim',0.12)
bcx=-0.74; bcy=-0.25; EDGE_DIR=[0.309,0.951]; NORM=[0.951,-0.309]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,1,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=12.8m floor0
panels(b,1,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=12.8m floor1
panels(b,2,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=7.1m floor0
panels(b,2,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=7.1m floor1
panels(b,3,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=6.1m floor0
panels(b,3,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=6.1m floor1
panels(b,4,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=4.4m floor0
panels(b,4,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 4 L=4.4m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=2.4m floor0
panels(b,5,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 5 L=2.4m floor1
panels(b,8,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 8 L=3.5m floor0
panels(b,8,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 8 L=3.5m floor1
panels(b,9,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 9 L=5.9m floor0
panels(b,9,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 9 L=5.9m floor1
panels(b,10,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 10 L=3.1m floor0
panels(b,10,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 10 L=3.1m floor1
panels(b,12,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 12 L=8.9m floor0
panels(b,12,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 12 L=8.9m floor1
panels(b,14,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 14 L=4.8m floor0
panels(b,14,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 14 L=4.8m floor1
panels(b,16,2,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 16 L=6.2m floor0
panels(b,16,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 16 L=6.2m floor1
panels(b,18,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 18 L=5.0m floor0
panels(b,18,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 18 L=5.0m floor1
panels(b,23,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 23 L=5.5m floor0
panels(b,23,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 23 L=5.5m floor1
b.porch(FRONT,width_frac=0.25,h=2.8,depth=1.9)
dormer(b,5.06,-7.09,7.56,w=1.15,d=1.35,h=1.25,yaw=1.257)
dormer(b,6.52,-2.60,7.56,w=1.15,d=1.35,h=1.25,yaw=1.257)
dormer(b,7.97,1.89,7.56,w=1.15,d=1.35,h=1.25,yaw=1.257)
b.chimney(-1.05,-2.30,TOTAL+0.75)
b.chimney(0.44,2.27,TOTAL+0.75)
# render1 fix: render1: double-gable roof mass oversize over sprawling held footprint; ridge lowered, held flag retained

# Independent review fix: held house read as a low fan roof; steep double-gable bellcast form, intersecting east front gable, brick lower/stucco upper stories, balconies and enlarged shed dormers added (still held)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
band(b,0,3.3,'brick',0.10); band(b,3.6,EAVE,'trim',0.07)
gablet(b,FRONT,t=0.5,w=4.6,h0=EAVE-2.4,h=TOTAL+1.0)
porch_cols(b,FRONT,width_frac=0.55,h=5.9,depth=1.6,ncols=4)
arch_front(b,FRONT,t=0.5,w=2.0,h0=0.2,h1=3.4)
dormer(b,5.06,-7.09,7.11,w=2.1,d=1.65,h=1.7,yaw=1.257)  # enlarged dormer (was buried)
dormer(b,6.52,-2.60,7.11,w=2.1,d=1.65,h=1.7,yaw=1.257)  # enlarged dormer (was buried)
dormer(b,7.97,1.89,7.11,w=2.1,d=1.65,h=1.7,yaw=1.257)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-1.05),b.cy+(-2.30),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(0.44),b.cy+(2.27),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st English Cottage brick 1st stucco 2nd, double-gable bellcast roof intersecting east front gable, shed dormers multi-light casements, hooded stained-glass entrance canopy east, balconies; photo east front. Footprint 400m2 sprawling vs house+terraces - see held check','Queue footprint 400m2 height 3.580477714538574 floors 2 score 74.5 front edge 16'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 400m2/26x28m sprawling irregular includes terraces/decks/garage mass beyond 2.5st house volume in photo; modelled on footprint, needs rematch',mismatch='footprint-oversize-terraces',az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
