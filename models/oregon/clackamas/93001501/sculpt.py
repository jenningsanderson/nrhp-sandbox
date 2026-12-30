#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93001501 Lewthwaite--Moffatt House, West Linn -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Queen Anne weatherboard, complex gable roof hips at south, corner tower conical roof, hip porch across primary facade wrap SE, 2nd-story porch pedimented gable, corbelled stucco chimney; photo east elevation
# Footprint-rooted on Overture GERS f8f52dc6-6377-4114-b41e-ccebcd683021 (queue area 195 m2, height 5.295156478881836, floors None, score 74.2).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f8f52dc6-6377-4114-b41e-ccebcd683021','version':2,
  'outline':[[-122.6120583,45.3601287],[-122.612072,45.3601291],[-122.6121527,45.360139],[-122.612167,45.3600894],[-122.6122246,45.3600967],[-122.6122474,45.360021],[-122.6122054,45.360017],[-122.6122107,45.36],[-122.6121893,45.359998],[-122.6121906,45.3599865],[-122.6121613,45.3599588],[-122.6121244,45.3599546],[-122.6120814,45.3599687],[-122.6120766,45.3599995],[-122.6120861,45.3600047],[-122.6120583,45.3601287]]},
]
footprints.use(FOOTPRINTS, name='Lewthwaite--Moffatt House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93001501'; AZ=90; EAVE=7.0; TOTAL=10.6; FRONT=14
b=B(REF,wall=(0.85, 0.82, 0.75),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.68; bcy=0.89; EDGE_DIR=[0.157,0.988]; NORM=[0.988,-0.157]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,1,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=6.4m floor0
panels(b,1,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=6.4m floor1
panels(b,2,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=5.6m floor0
panels(b,2,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=5.6m floor1
panels(b,3,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=4.6m floor0
panels(b,3,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=4.6m floor1
panels(b,4,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=8.6m floor0
panels(b,4,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 4 L=8.6m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=3.3m floor0
panels(b,5,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 5 L=3.3m floor1
panels(b,9,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 9 L=3.8m floor0
panels(b,9,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 9 L=3.8m floor1
panels(b,10,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 10 L=2.9m floor0
panels(b,10,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 10 L=2.9m floor1
panels(b,11,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 11 L=3.7m floor0
panels(b,11,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 11 L=3.7m floor1
panels(b,12,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 12 L=3.4m floor0
panels(b,12,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 12 L=3.4m floor1
panels(b,14,4,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 14 L=13.9m floor0
panels(b,14,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 14 L=13.9m floor1
b.porch(FRONT,width_frac=0.9,h=3.0,depth=2.1)
dormer(b,3.93,0.16,8.08,w=1.15,d=1.35,h=1.25,yaw=1.413)
b.chimney(-0.23,1.55,TOTAL+0.75)
b.tower(4.5,4.5,3.4,8.8,2.8)  # corner tower conical roof repositioned to front corner per photo
# render1 fix: render1: corner tower sat detached at rear; moved to front corner

# Independent review fix: corner tower with conical roof was hidden/undersized and two-storey porch was a slab; front-corner turret, two-level porch and pedimented upper gable added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
turret(b,_a[0],_a[1],r=1.9,h=EAVE+1.4,spire=3.0,n=10)
porch_cols(b,FRONT,width_frac=0.9,h=3.0,depth=2.1,ncols=6)
porch_cols(b,FRONT,width_frac=0.9,h=6.0,depth=2.1,ncols=6)
gablet(b,FRONT,t=0.5,w=3.2,h0=5.6,h=TOTAL+0.2)
dormer(b,3.93,0.16,7.63,w=2.1,d=1.65,h=1.7,yaw=1.413)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-0.23),b.cy+(1.55),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Queen Anne weatherboard, complex gable roof hips at south, corner tower conical roof, hip porch across primary facade wrap SE, 2nd-story porch pedimented gable, corbelled stucco chimney; photo east elevation','Queue footprint 195m2 height 5.295156478881836 floors None score 74.2 front edge 14'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
