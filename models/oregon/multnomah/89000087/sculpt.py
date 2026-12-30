#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000087 Italian Gardeners and Ranchers Association Market Building, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1922 Italian Gardeners market, reinforced concrete square plan full basement, flat roof full parapet, 8 bays stepped pilasters, east display windows upper multi-pane casements, loading bays north/south docks west, parapet frieze flower motifs; photo east elevation
# Footprint-rooted on Overture GERS d3efee86-9ff9-4531-8d23-398c84729f33 (queue area 3331 m2, height 12.8, floors None, score 41.5). Front edge 7 (E, 15.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d3efee86-9ff9-4531-8d23-398c84729f33','version':2,
  'outline':[[-122.6626137,45.5136],[-122.6627058,45.5136001],[-122.662707,45.5130577],[-122.6626284,45.5130576],[-122.6621094,45.513057],[-122.6619992,45.5130569],[-122.661999,45.5131391],[-122.6619988,45.5132575],[-122.6619985,45.5133928],[-122.6619982,45.5134962],[-122.661998,45.5135993],[-122.6620571,45.5135993],[-122.6623428,45.5135997],[-122.6626137,45.5136]]},
]
footprints.use(FOOTPRINTS, name='Italian Gardeners and Ranchers Association Market Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='89000087'; AZ=65; EAVE=10.2; TOTAL=11.0; FRONT=7
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.87, 0.8),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,2,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 0 L=7.2m floor0
panels(b,0,2,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 0 L=7.2m floor1
panels(b,1,14,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 1 L=60.0m floor0
panels(b,1,14,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 1 L=60.0m floor1
panels(b,2,2,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 2 L=6.1m floor0
panels(b,2,2,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 2 L=6.1m floor1
panels(b,3,12,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 3 L=40.5m floor0
panels(b,3,12,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 3 L=40.5m floor1
panels(b,4,3,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 4 L=8.6m floor0
panels(b,4,3,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 4 L=8.6m floor1
panels(b,5,3,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 5 L=9.1m floor0
panels(b,5,3,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 5 L=9.1m floor1
panels(b,6,4,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 6 L=13.1m floor0
panels(b,6,4,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 6 L=13.1m floor1
panels(b,7,4,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 7 L=15.0m floor0
panels(b,7,4,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 7 L=15.0m floor1
panels(b,8,3,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 8 L=11.4m floor0
panels(b,8,3,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 8 L=11.4m floor1
panels(b,9,3,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 9 L=11.4m floor0
panels(b,9,3,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 9 L=11.4m floor1
panels(b,10,1,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 10 L=4.6m floor0
panels(b,10,1,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 10 L=4.6m floor1
panels(b,11,7,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 11 L=22.3m floor0
panels(b,11,7,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 11 L=22.3m floor1
panels(b,12,6,0.25,4.40,w=2.20,arch=False,door_at=None)  # edge 12 L=21.1m floor0
panels(b,12,6,6.20,9.00,w=1.45,arch=False,door_at=None)  # edge 12 L=21.1m floor1
# render1 fix: pilaster/frieze band too subtle; strengthened parapet band and glazing
band2(b,9.45,10.05,'trim',off=0.20)  # cornice/belt course
# independent review fix: eave raised 8.8->10.2m toward Overture height/photo proportions, east 8-bay stepped pilasters and parapet frieze band added, display/upper casement panels enlarged
finish(b,EAVE,TOTAL,['1922 Italian Gardeners market, reinforced concrete square plan full basement, flat roof full parapet, 8 bays stepped pilasters, east display windows upper multi-pane casements, loading bays north/south docks west, parapet frieze flower motifs; photo east elevation', 'Queue footprint 3331m2 height 12.8 floors None score 41.5 front edge 7 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
