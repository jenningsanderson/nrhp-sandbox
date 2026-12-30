#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000926 Smith, Alfred H. and Mary E., House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1.5st Arts&Crafts brick 1st stucco half-story, jerkinhead roof interior+exterior end chimneys, daylight basement veranda Doric columns; photo front
# Footprint-rooted on Overture GERS 17ed00b3-d245-44bf-bebf-837938ab4553 (queue area 207 m2, height 8.0, floors 2, score 74.1).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'17ed00b3-d245-44bf-bebf-837938ab4553','version':1,
  'outline':[[-122.6987535,45.5068513],[-122.6987498,45.5068718],[-122.6988328,45.5068859],[-122.6988431,45.5068653],[-122.6988722,45.5068679],[-122.6988992,45.5068172],[-122.6989197,45.506773],[-122.698904,45.5067686],[-122.6989102,45.5067559],[-122.6988583,45.5067397],[-122.6988542,45.5067492],[-122.6987911,45.50673],[-122.6987915,45.5067394],[-122.6987466,45.5067308],[-122.6986862,45.5068401],[-122.698702,45.5068461],[-122.6987085,45.5068412],[-122.6987535,45.5068513]]},
]
footprints.use(FOOTPRINTS, name='Smith, Alfred H. and Mary E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='07000926'; AZ=45; EAVE=5.2; TOTAL=9.2; FRONT=1
b=B(REF,wall=(0.66, 0.5, 0.42),roof=(0.33, 0.31, 0.29),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
band(b,3.3,3.6,'trim',0.12)
bcx=0.53; bcy=0.11; EDGE_DIR=[-0.972,0.234]; NORM=[0.234,0.972]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,1,2,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 1 L=6.7m floor0
panels(b,1,2,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 1 L=6.7m floor1
panels(b,2,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=2.4m floor0
panels(b,2,1,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 2 L=2.4m floor1
panels(b,4,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=6.0m floor0
panels(b,4,2,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 4 L=6.0m floor1
panels(b,5,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=5.1m floor0
panels(b,5,2,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 5 L=5.1m floor1
panels(b,8,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 8 L=4.4m floor0
panels(b,8,1,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 8 L=4.4m floor1
panels(b,10,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 10 L=5.4m floor0
panels(b,10,2,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 10 L=5.4m floor1
panels(b,12,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 12 L=3.6m floor0
panels(b,12,1,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 12 L=3.6m floor1
panels(b,13,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 13 L=13.0m floor0
panels(b,13,4,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 13 L=13.0m floor1
panels(b,16,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 16 L=3.7m floor0
panels(b,16,1,3.9,5.0,w=0.95,arch=False,door_at=None)  # edge 16 L=3.7m floor1
b.porch(FRONT,width_frac=0.5,h=2.8,depth=1.9)
b.chimney(2.22,0.06,TOTAL+0.75)
b.chimney(-0.63,0.74,TOTAL+0.75)
# render1 fix: render1: jerkinhead shallow, stucco half-story band weak; ridge raised

# Independent review fix: tall narrow stained-glass tower, jerkinhead roof and Doric veranda missing; tower gablet with tall arch, brick lower/stucco upper bands and columned veranda added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.22,w=2.4,h0=2.8,h=TOTAL+0.7); arch_front(b,FRONT,t=0.22,w=1.5,h0=0.4,h1=6.4)
band(b,0,3.3,'brick',0.10); band(b,3.6,EAVE,'trim',0.07)
porch_cols(b,FRONT,width_frac=0.55,h=2.9,depth=2.1,ncols=4)
chimney_at(b,b.cx+(2.22),b.cy+(0.06),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(-0.63),b.cy+(0.74),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['1.5st Arts&Crafts brick 1st stucco half-story, jerkinhead roof interior+exterior end chimneys, daylight basement veranda Doric columns; photo front','Queue footprint 207m2 height 8.0 floors 2 score 74.1 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=170,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
