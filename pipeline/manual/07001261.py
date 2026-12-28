#!/usr/bin/env python3
# 07001261 Pearson Mortuary, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1st Neoclassical red brick white quoining, low-pitch gable symmetrical massed plan, Tuscan porch columns turned-balustrade roof railing, south entrance facade, detached hip garage NE; photo south facade
# Footprint-rooted on Overture GERS e870f667-9fbe-4f41-822a-970ec7e1b3b9 (queue area 609 m2, height 9.3, floors 1, score 74.0).
import sys,math
sys.path.insert(0,'pipeline/manual')
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='07001261'; AZ=180; EAVE=4.6; TOTAL=7.4; FRONT=11
b=B(REF,wall=(0.58, 0.34, 0.28),roof=(0.34, 0.32, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.76; bcy=1.22; EDGE_DIR=[1.000,-0.004]; NORM=[-0.004,-1.000]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,7,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 0 L=22.8m floor0
panels(b,1,1,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 1 L=3.2m floor0
panels(b,2,2,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor0
panels(b,3,3,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 3 L=8.9m floor0
panels(b,4,2,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 4 L=7.7m floor0
panels(b,5,3,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 5 L=10.5m floor0
panels(b,6,4,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 6 L=12.2m floor0
panels(b,7,2,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor0
panels(b,8,2,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 8 L=6.0m floor0
panels(b,9,2,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 9 L=7.3m floor0
panels(b,10,1,0.9,3.0,w=0.95,arch=False,door_at=None)  # edge 10 L=4.2m floor0
panels(b,11,7,0.9,3.0,w=0.95,arch=False,door_at=3)  # edge 11 L=21.1m floor0
b.porch(FRONT,width_frac=0.6,h=3.2,depth=2.4)
b.chimney(0.35,0.07,TOTAL+0.75)
# render1 fix: render1: low gable over merged mortuary+garage read flat; ridge raised, held retained

# Independent review fix: held mortuary roof was gable fan not sloping hip with four dormers, and full Tuscan porch was a slab; hip overlay, dormers, full columned porch with roof railing and white quoins added (still held)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
[dormer(b,_mid[0]+(_c[0]-_a[0])*(t-0.5)*0.7+_n[0]*3.2,_mid[1]+(_c[1]-_a[1])*(t-0.5)*0.7+_n[1]*3.2,EAVE+0.5,w=1.8,d=1.5,h=1.4,yaw=_yaw) for t in (0.2,0.4,0.6,0.8)]
porch_cols(b,FRONT,width_frac=0.92,h=3.2,depth=2.4,ncols=4)
porch_cols(b,FRONT,width_frac=0.92,h=4.15,depth=2.4,ncols=4,roof_mat='trim')
[b.box('trim',p[0],p[1],0,EAVE,0.4,0.4) for p in b.pts[::4]]
chimney_at(b,b.cx+(0.35),b.cy+(0.07),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['1st Neoclassical red brick white quoining, low-pitch gable symmetrical massed plan, Tuscan porch columns turned-balustrade roof railing, south entrance facade, detached hip garage NE; photo south facade','Queue footprint 609m2 height 9.3 floors 1 score 74.0 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 609m2 merges single-story mortuary with detached contributing garage at NE corner into one mass; modelled on footprint, needs split/rematch',mismatch='footprint-merged-garage',az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
