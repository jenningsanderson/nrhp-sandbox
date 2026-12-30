#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05001539 Lewthwaite, Alexander and Cornelia, House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: French Renaissance 2st soft-white plaster, steep slate hip roof, formal west facade arched entry balcony pediment; photo entry + steep roof
# Footprint-rooted on Overture GERS eb87849c-bd73-434f-b77c-afdfc8d1533c (queue area 573 m2, height 6.1, floors 2, score 34.6). Front edge 14 (13.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'eb87849c-bd73-434f-b77c-afdfc8d1533c','version':1,
  'outline':[[-122.696526,45.5171175],[-122.6965375,45.5171266],[-122.6965705,45.5171166],[-122.6965657,45.5171057],[-122.6965767,45.517104],[-122.6965838,45.5171148],[-122.6966037,45.5171097],[-122.6965987,45.5170957],[-122.69672,45.5170636],[-122.6966862,45.5169953],[-122.6966532,45.5170069],[-122.6966432,45.5169789],[-122.6966741,45.5169705],[-122.6966553,45.5169458],[-122.6966927,45.5169325],[-122.6966391,45.5168161],[-122.6965574,45.5168349],[-122.6965407,45.5168054],[-122.6964018,45.5168441],[-122.6964574,45.5169558],[-122.6964267,45.5169705],[-122.6964612,45.517056],[-122.6964996,45.5171258],[-122.696526,45.5171175]]},
]
footprints.use(FOOTPRINTS, name='Lewthwaite, Alexander and Cornelia, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='05001539'; AZ=-102; EAVE=6.8; TOTAL=11.2; FRONT=14
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.32, 0.34, 0.38),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,1,1,0.85,2.40,w=0.95,arch=True)  # edge 1 L=2.8m floor0
panels(b,1,1,3.95,5.50,w=0.95,arch=True)  # edge 1 L=2.8m floor1
panels(b,7,3,0.85,2.40,w=0.95,arch=True)  # edge 7 L=10.1m floor0
panels(b,7,3,3.95,5.50,w=0.95,arch=True)  # edge 7 L=10.1m floor1
panels(b,8,2,0.85,2.40,w=0.95,arch=True)  # edge 8 L=8.0m floor0
panels(b,8,2,3.95,5.50,w=0.95,arch=True)  # edge 8 L=8.0m floor1
panels(b,9,1,0.85,2.40,w=0.95,arch=True)  # edge 9 L=2.9m floor0
panels(b,9,1,3.95,5.50,w=0.95,arch=True)  # edge 9 L=2.9m floor1
panels(b,10,1,0.85,2.40,w=0.95,arch=True)  # edge 10 L=3.2m floor0
panels(b,10,1,3.95,5.50,w=0.95,arch=True)  # edge 10 L=3.2m floor1
panels(b,12,1,0.85,2.40,w=0.95,arch=True)  # edge 12 L=3.1m floor0
panels(b,12,1,3.95,5.50,w=0.95,arch=True)  # edge 12 L=3.1m floor1
panels(b,13,1,0.85,2.40,w=0.95,arch=True)  # edge 13 L=3.3m floor0
panels(b,13,1,3.95,5.50,w=0.95,arch=True)  # edge 13 L=3.3m floor1
panels(b,14,4,0.85,2.40,w=0.95,arch=True,door_at=2)  # edge 14 L=13.5m floor0
panels(b,14,4,3.95,5.50,w=0.95,arch=True)  # edge 14 L=13.5m floor1
panels(b,15,2,0.85,2.40,w=0.95,arch=True)  # edge 15 L=6.7m floor0
panels(b,15,2,3.95,5.50,w=0.95,arch=True)  # edge 15 L=6.7m floor1
panels(b,16,1,0.85,2.40,w=0.95,arch=True)  # edge 16 L=3.5m floor0
panels(b,16,1,3.95,5.50,w=0.95,arch=True)  # edge 16 L=3.5m floor1
panels(b,17,3,0.85,2.40,w=0.95,arch=True)  # edge 17 L=11.6m floor0
panels(b,17,3,3.95,5.50,w=0.95,arch=True)  # edge 17 L=11.6m floor1
panels(b,18,4,0.85,2.40,w=0.95,arch=True)  # edge 18 L=13.1m floor0
panels(b,18,4,3.95,5.50,w=0.95,arch=True)  # edge 18 L=13.1m floor1
panels(b,19,1,0.85,2.40,w=0.95,arch=True)  # edge 19 L=2.9m floor0
panels(b,19,1,3.95,5.50,w=0.95,arch=True)  # edge 19 L=2.9m floor1
panels(b,20,3,0.85,2.40,w=0.95,arch=True)  # edge 20 L=9.8m floor0
panels(b,20,3,3.95,5.50,w=0.95,arch=True)  # edge 20 L=9.8m floor1
panels(b,21,2,0.85,2.40,w=0.95,arch=True)  # edge 21 L=8.3m floor0
panels(b,21,2,3.95,5.50,w=0.95,arch=True)  # edge 21 L=8.3m floor1
arch_front(b,FRONT,t=0.5,w=2.2,h0=0.1,h1=4.6); # reviewer: trim slab removed  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
gablet(b,FRONT,t=0.5,w=4.2,h0=6.6,h=10.6); chimney_at(b,b.cx-5,b.cy,11.8)
# Independent reviewer fix (tranche29, separate agent): DEMOTED by reviewer; entry arch narrowed to pavilion scale, trim bay slab replaced by balcony band, azimuth to west front
bay(b,FRONT,t=0.5,w=3.0,depth=0.6,h0=3.6,h1=4.1,mat='trim')
finish(b,EAVE,TOTAL,['French Renaissance 2st soft-white plaster, steep slate hip roof, formal west facade arched entry balcony pediment; photo entry + steep roof','Queue footprint 573m2 height 6.1 floors 2 score 34.6 front edge 14'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 573m2 bbox25x36m vs 2st French Renaissance house+1st garage wing/greenhouse terrace in Sec7/photo; merges terrace/greenhouse/drive, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
