#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000118 Waverley Country Club Clubhouse, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: Colonial Revival wood clubhouse 64,000sqft, columned central portico Palladian doorway, double cross gable, shed dormers, steep gambrel-like roof white siding; Photos PDF is placeholder, exterior photo embedded in Text PDF viewed
# Footprint-rooted on Overture GERS b2249e61-4fbe-4aee-921f-170f9ec208e6 (queue area 509 m2, height 7.3, floors 2, score 74.3).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b2249e61-4fbe-4aee-921f-170f9ec208e6','version':1,
  'outline':[[-122.6602953,45.4508348],[-122.6602954,45.4508387],[-122.6605581,45.4508328],[-122.6605579,45.4508269],[-122.6606079,45.450826],[-122.6606052,45.4507545],[-122.660551,45.4507556],[-122.6605463,45.4506313],[-122.6604573,45.450633],[-122.6604585,45.4506633],[-122.6603806,45.4506648],[-122.6603803,45.450656],[-122.6602399,45.4506586],[-122.6602423,45.4507212],[-122.660291,45.4507203],[-122.660294,45.4507643],[-122.6602398,45.4507653],[-122.6602425,45.4508358],[-122.6602953,45.4508348]]},
]
footprints.use(FOOTPRINTS, name='Waverley Country Club Clubhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='13000118'; AZ=90; EAVE=5.2; TOTAL=8.2; FRONT=16
b=B(REF,wall=(0.9, 0.88, 0.83),roof=(0.3, 0.29, 0.28),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-2.11; bcy=-1.47; EDGE_DIR=[-0.027,1.000]; NORM=[1.000,0.027]
gable_prism(b,bcx,bcy,22.4,28.6,EAVE,6.85,axis='x',over=0.4,yaw=1.598)
gable_prism(b,bcx,bcy,20.6,17.7,6.85,TOTAL,axis='x',over=0.3,yaw=1.598)
panels(b,1,7,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=20.5m floor0
panels(b,1,7,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 1 L=20.5m floor1
panels(b,3,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=3.9m floor0
panels(b,3,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 3 L=3.9m floor1
panels(b,4,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=7.9m floor0
panels(b,4,3,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 4 L=7.9m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=4.2m floor0
panels(b,5,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 5 L=4.2m floor1
panels(b,6,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 6 L=13.7m floor0
panels(b,6,4,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 6 L=13.7m floor1
panels(b,7,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 7 L=7.0m floor0
panels(b,7,2,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 7 L=7.0m floor1
panels(b,8,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 8 L=3.4m floor0
panels(b,8,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 8 L=3.4m floor1
panels(b,9,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 9 L=6.1m floor0
panels(b,9,2,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 9 L=6.1m floor1
panels(b,11,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 11 L=11.0m floor0
panels(b,11,4,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 11 L=11.0m floor1
panels(b,12,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 12 L=6.9m floor0
panels(b,12,2,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 12 L=6.9m floor1
panels(b,13,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 13 L=3.8m floor0
panels(b,13,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 13 L=3.8m floor1
panels(b,14,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 14 L=4.9m floor0
panels(b,14,2,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 14 L=4.9m floor1
panels(b,15,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 15 L=4.2m floor0
panels(b,15,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 15 L=4.2m floor1
panels(b,16,3,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 16 L=7.8m floor0
panels(b,16,3,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 16 L=7.8m floor1
panels(b,17,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 17 L=4.1m floor0
panels(b,17,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 17 L=4.1m floor1
b.porch(FRONT,width_frac=0.3,h=3.4,depth=2.2)
dormer(b,7.70,-5.24,6.10,w=1.15,d=1.35,h=1.25,yaw=1.598)
dormer(b,7.59,-1.21,6.10,w=1.15,d=1.35,h=1.25,yaw=1.598)
dormer(b,7.48,2.82,6.10,w=1.15,d=1.35,h=1.25,yaw=1.598)
b.chimney(-1.67,-0.94,TOTAL+0.75)
# render1 fix: render1: gambrel notch/dormer row cluttered on fragment footprint; dormers reduced, ridge lowered, held retained

# Independent review fix: held clubhouse fragment lacked columned central portico, Palladian doorway and steep cross-gambrel; tall portico, arched entry, gambrel gablet and enlarged shed dormers added (still held)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.34,h=4.6,depth=2.6,ncols=4)
arch_front(b,FRONT,t=0.5,w=3.0,h0=0.2,h1=4.4)
gablet(b,FRONT,t=0.5,w=6.0,h0=EAVE-1.4,h=TOTAL+0.8)
dormer(b,7.70,-5.24,5.65,w=2.1,d=1.65,h=1.7,yaw=1.598)  # enlarged dormer (was buried)
dormer(b,7.59,-1.21,5.65,w=2.1,d=1.65,h=1.7,yaw=1.598)  # enlarged dormer (was buried)
dormer(b,7.48,2.82,5.65,w=2.1,d=1.65,h=1.7,yaw=1.598)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-1.67),b.cy+(-0.94),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['Colonial Revival wood clubhouse 64,000sqft, columned central portico Palladian doorway, double cross gable, shed dormers, steep gambrel-like roof white siding; Photos PDF is placeholder, exterior photo embedded in Text PDF viewed','Queue footprint 509m2 height 7.3 floors 2 score 74.3 front edge 16'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 509m2 is only a fragment of 64,000sqft clubhouse (1913 2st + 1930 addition); modelled on footprint, needs rematch to full building',mismatch='footprint-fragment',az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
