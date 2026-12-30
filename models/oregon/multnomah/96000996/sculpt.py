#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000996 American Can Company Complex, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: Industrial complex: reinforced concrete/brick/hollow tile, yellow brick, cream concrete accents, flat tar roofs, 3st office with central projecting entry bay+flagpole, paired 1/1 sash, pilasters; photo looking NW at E+S elevations
# Footprint-rooted on Overture GERS e10910f6-9def-4928-8d0f-e1de3a4a0bf4 (queue area 8814 m2, height 13.0, floors 4, score 74.9).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e10910f6-9def-4928-8d0f-e1de3a4a0bf4','version':2,
  'outline':[[-122.7062312,45.5380645],[-122.7062428,45.5383021],[-122.7067158,45.5382908],[-122.7066846,45.53765],[-122.7062211,45.5376611],[-122.7053586,45.5376817],[-122.7053778,45.5380767],[-122.705382,45.5381638],[-122.7053855,45.5382359],[-122.7054177,45.5388947],[-122.7054828,45.5388932],[-122.7054862,45.5388931],[-122.7054899,45.5389671],[-122.7057382,45.5389611],[-122.7057368,45.5389312],[-122.7059408,45.5389263],[-122.7059382,45.5388732],[-122.7059324,45.5387538],[-122.7057695,45.5387576],[-122.7057444,45.5382439],[-122.7059213,45.5382397],[-122.7059132,45.5380722],[-122.7062312,45.5380645]]},
]
footprints.use(FOOTPRINTS, name='American Can Company Complex')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96000996'; AZ=90; EAVE=12.0; TOTAL=12.6; FRONT=8
b=B(REF,wall=(0.78, 0.66, 0.45),roof=(0.3, 0.3, 0.3),trim=(0.85, 0.82, 0.74),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-15.30; bcy=-12.02; EDGE_DIR=[-0.034,0.999]; NORM=[0.999,0.034]
b.flat_roof(EAVE)
panels(b,0,4,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 0 L=26.3m floor0
panels(b,0,4,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 0 L=26.3m floor1
panels(b,0,4,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 0 L=26.3m floor2
panels(b,0,4,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 0 L=26.3m floor3
panels(b,1,6,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 1 L=36.9m floor0
panels(b,1,6,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 1 L=36.9m floor1
panels(b,1,6,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 1 L=36.9m floor2
panels(b,1,6,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 1 L=36.9m floor3
panels(b,2,11,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 2 L=70.9m floor0
panels(b,2,11,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 2 L=70.9m floor1
panels(b,2,11,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 2 L=70.9m floor2
panels(b,2,11,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 2 L=70.9m floor3
panels(b,3,6,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 3 L=36.2m floor0
panels(b,3,6,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 3 L=36.2m floor1
panels(b,3,6,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 3 L=36.2m floor2
panels(b,3,6,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 3 L=36.2m floor3
panels(b,4,10,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 4 L=67.3m floor0
panels(b,4,10,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 4 L=67.3m floor1
panels(b,4,10,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 4 L=67.3m floor2
panels(b,4,10,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 4 L=67.3m floor3
panels(b,5,7,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 5 L=43.7m floor0
panels(b,5,7,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 5 L=43.7m floor1
panels(b,5,7,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 5 L=43.7m floor2
panels(b,5,7,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 5 L=43.7m floor3
panels(b,6,1,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 6 L=9.6m floor0
panels(b,6,1,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 6 L=9.6m floor1
panels(b,6,1,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 6 L=9.6m floor2
panels(b,6,1,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 6 L=9.6m floor3
panels(b,7,1,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 7 L=8.0m floor0
panels(b,7,1,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 7 L=8.0m floor1
panels(b,7,1,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 7 L=8.0m floor2
panels(b,7,1,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 7 L=8.0m floor3
panels(b,8,11,1.0,3.2,w=1.8,arch=False,door_at=5)  # edge 8 L=72.9m floor0
panels(b,8,11,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 8 L=72.9m floor1
panels(b,8,11,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 8 L=72.9m floor2
panels(b,8,11,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 8 L=72.9m floor3
panels(b,9,1,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 9 L=5.1m floor0
panels(b,9,1,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 9 L=5.1m floor1
panels(b,9,1,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 9 L=5.1m floor2
panels(b,9,1,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 9 L=5.1m floor3
panels(b,10,1,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 10 L=8.2m floor0
panels(b,10,1,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 10 L=8.2m floor1
panels(b,10,1,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 10 L=8.2m floor2
panels(b,10,1,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 10 L=8.2m floor3
panels(b,11,3,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 11 L=19.4m floor0
panels(b,11,3,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 11 L=19.4m floor1
panels(b,11,3,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 11 L=19.4m floor2
panels(b,11,3,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 11 L=19.4m floor3
panels(b,12,1,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 12 L=3.3m floor0
panels(b,12,1,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 12 L=3.3m floor1
panels(b,12,1,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 12 L=3.3m floor2
panels(b,12,1,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 12 L=3.3m floor3
panels(b,13,2,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 13 L=15.9m floor0
panels(b,13,2,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 13 L=15.9m floor1
panels(b,13,2,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 13 L=15.9m floor2
panels(b,13,2,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 13 L=15.9m floor3
panels(b,14,1,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 14 L=5.9m floor0
panels(b,14,1,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 14 L=5.9m floor1
panels(b,14,1,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 14 L=5.9m floor2
panels(b,14,1,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 14 L=5.9m floor3
panels(b,15,2,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 15 L=13.2m floor0
panels(b,15,2,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 15 L=13.2m floor1
panels(b,15,2,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 15 L=13.2m floor2
panels(b,15,2,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 15 L=13.2m floor3
panels(b,16,2,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 16 L=12.7m floor0
panels(b,16,2,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 16 L=12.7m floor1
panels(b,16,2,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 16 L=12.7m floor2
panels(b,16,2,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 16 L=12.7m floor3
panels(b,17,9,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 17 L=56.8m floor0
panels(b,17,9,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 17 L=56.8m floor1
panels(b,17,9,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 17 L=56.8m floor2
panels(b,17,9,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 17 L=56.8m floor3
panels(b,18,2,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 18 L=13.8m floor0
panels(b,18,2,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 18 L=13.8m floor1
panels(b,18,2,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 18 L=13.8m floor2
panels(b,18,2,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 18 L=13.8m floor3
panels(b,19,3,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 19 L=18.5m floor0
panels(b,19,3,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 19 L=18.5m floor1
panels(b,19,3,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 19 L=18.5m floor2
panels(b,19,3,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 19 L=18.5m floor3
panels(b,20,4,1.0,3.2,w=1.8,arch=False,door_at=None)  # edge 20 L=24.8m floor0
panels(b,20,4,4.2,6.4,w=1.8,arch=False,door_at=None)  # edge 20 L=24.8m floor1
panels(b,20,4,7.4,9.6,w=1.8,arch=False,door_at=None)  # edge 20 L=24.8m floor2
panels(b,20,4,10.4,12.0,w=1.8,arch=False,door_at=None)  # edge 20 L=24.8m floor3
# render1 fix: render1: window grid too dense for industrial sash pairs; spacing widened, held complex mass unchanged

# Independent review fix: held complex read as one flat mass; office entry bay with flagpole, belt courses, massive brick smoke stack and manufacturing water tower added (still held, merged footprint)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
cap(b,EAVE+0.55,mat='roof',off=0.1)
band2(b,3.6,3.95,'trim',0.14)
band2(b,7.4,7.75,'trim',0.14)
bay(b,FRONT,t=0.5,w=5.0,depth=1.2,h0=0,h1=EAVE-0.6)
b.box('trim',_mid[0]+_n[0]*1.8,_mid[1]+_n[1]*1.8,0,EAVE+7,0.14,0.14)  # flagpole
prism(b,b.cx+18,b.cy-10,2.2,0,26,mat='brick',n=12)  # smoke stack
prism(b,b.cx-24,b.cy+14,3.4,15,19,mat='stone',n=12); cone(b,b.cx-24,b.cy+14,3.9,19,21.5,mat='roof',n=12)  # water tower
finish(b,EAVE,TOTAL,['Industrial complex: reinforced concrete/brick/hollow tile, yellow brick, cream concrete accents, flat tar roofs, 3st office with central projecting entry bay+flagpole, paired 1/1 sash, pilasters; photo looking NW at E+S elevations','Queue footprint 8814m2 height 13.0 floors 4 score 74.9 front edge 8'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 8814m2 merges whole American Can complex (office/manufacturing/service buildings of differing heights) into one mass; modelled on footprint, needs split/rematch',mismatch='footprint-merged-complex',az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
