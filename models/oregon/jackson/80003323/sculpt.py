#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003323 BPOE Lodge No. 1168, Medford -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: Beaux-Arts Classicism Elks lodge 3st square plan 85ft street frontages, grey pressed brick over concrete ground story, bowed corner entrance bay/portico colossal Corinthian columns, double piazzas, attic parapet + entablature, wreath clock; photo corner bow + piazzas
# Footprint-rooted on Overture GERS 1ba7e4bd-492a-4fe4-885f-def8f00343ba (queue area 918 m2, height 9.821479797363281, floors None, score 45.0). Front edge 27 (S, 8.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1ba7e4bd-492a-4fe4-885f-def8f00343ba','version':3,
  'outline':[[-122.8735261,42.3284316],[-122.8734648,42.3284635],[-122.873463,42.3284644],[-122.8734634,42.3284647],[-122.8737811,42.3288012],[-122.8738589,42.3287607],[-122.8737739,42.3286707],[-122.8738483,42.328632],[-122.8738292,42.3286117],[-122.8739277,42.3285605],[-122.8739366,42.3285559],[-122.8739112,42.3285291],[-122.8739412,42.3285135],[-122.8738566,42.3284238],[-122.8738326,42.3284363],[-122.8738259,42.3284358],[-122.8738188,42.3284264],[-122.8738081,42.3284162],[-122.8737998,42.3284098],[-122.8737884,42.3284021],[-122.8737806,42.3283981],[-122.8737752,42.3283953],[-122.8737533,42.3283889],[-122.8737309,42.3283876],[-122.8737239,42.328388],[-122.8737119,42.3283888],[-122.8736896,42.3283945],[-122.8736664,42.3284027],[-122.8736374,42.3284172],[-122.8736098,42.3283881],[-122.8735261,42.3284316]]},
]
footprints.use(FOOTPRINTS, name='BPOE Lodge No. 1168')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003323'; AZ=0; EAVE=13.2; TOTAL=14.6; FRONT=27
b=B(REF,wall=(0.62, 0.6, 0.57),roof=(0.35, 0.33, 0.31),trim=(0.9, 0.88, 0.82),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,2,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 0 L=6.2m floor0
panels(b,0,2,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 0 L=6.2m floor1
panels(b,0,2,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 0 L=6.2m floor2
panels(b,1,9,0.85,3.14,w=1.25,arch=True,door_at=None)  # edge 1 L=45.5m floor0
panels(b,1,9,5.25,7.54,w=1.25,arch=False,door_at=None)  # edge 1 L=45.5m floor1
panels(b,1,9,9.65,11.94,w=1.25,arch=False,door_at=None)  # edge 1 L=45.5m floor2
panels(b,2,2,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 2 L=7.8m floor0
panels(b,2,2,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 2 L=7.8m floor1
panels(b,2,2,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 2 L=7.8m floor2
panels(b,3,4,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 3 L=12.2m floor0
panels(b,3,4,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 3 L=12.2m floor1
panels(b,3,4,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 3 L=12.2m floor2
panels(b,4,2,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 4 L=7.5m floor0
panels(b,4,2,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 4 L=7.5m floor1
panels(b,4,2,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 4 L=7.5m floor2
panels(b,5,1,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 5 L=2.7m floor0
panels(b,5,1,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 5 L=2.7m floor1
panels(b,5,1,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 5 L=2.7m floor2
panels(b,6,3,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 6 L=9.9m floor0
panels(b,6,3,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 6 L=9.9m floor1
panels(b,6,3,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 6 L=9.9m floor2
panels(b,8,1,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 8 L=3.6m floor0
panels(b,8,1,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 8 L=3.6m floor1
panels(b,8,1,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 8 L=3.6m floor2
panels(b,9,1,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 9 L=3.0m floor0
panels(b,9,1,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 9 L=3.0m floor1
panels(b,9,1,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 9 L=3.0m floor2
panels(b,10,4,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 10 L=12.1m floor0
panels(b,10,4,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 10 L=12.1m floor1
panels(b,10,4,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 10 L=12.1m floor2
panels(b,11,1,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 11 L=2.4m floor0
panels(b,11,1,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 11 L=2.4m floor1
panels(b,11,1,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 11 L=2.4m floor2
panels(b,25,1,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 25 L=2.9m floor0
panels(b,25,1,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 25 L=2.9m floor1
panels(b,25,1,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 25 L=2.9m floor2
panels(b,26,1,0.85,3.14,w=0.95,arch=True,door_at=None)  # edge 26 L=3.9m floor0
panels(b,26,1,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 26 L=3.9m floor1
panels(b,26,1,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 26 L=3.9m floor2
panels(b,27,2,0.85,3.14,w=0.95,arch=True,door_at=1)  # edge 27 L=8.4m floor0
panels(b,27,2,5.25,7.54,w=0.95,arch=False,door_at=None)  # edge 27 L=8.4m floor1
panels(b,27,2,9.65,11.94,w=0.95,arch=False,door_at=None)  # edge 27 L=8.4m floor2
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=11.6,depth=2.2,ncols=4)
band2(b,12.2,13.2,'trim',0.22)
arch_front(b,FRONT,t=0.5,w=3.6,h0=0.2,h1=8.5)
turret(b,-7.0,-6.0,r=2.6,h=12.9,spire=0.0,mat='wall')  # render1 fix: bowed SW corner bay was missing/flat in render1
# Independent reviewer fix (tranche27, separate agent): bowed corner turret spire removed (bow bay, not tower), portico columns raised to entablature, entry arch heightened, parapet clock added; footprint includes documented 1920s additions
bay(b,FRONT,t=0.5,w=1.6,depth=0.4,h0=12.3,h1=13.8,mat='trim')  # reviewer: wreath clock on attic parapet (Sec7/photo)
finish(b,EAVE,TOTAL,['Beaux-Arts Classicism Elks lodge 3st square plan 85ft street frontages, grey pressed brick over concrete ground story, bowed corner entrance bay/portico colossal Corinthian columns, double piazzas, attic parapet + entablature, wreath clock; photo corner bow + piazzas','Queue footprint 918m2 height 9.821479797363281 floors None score 45.0 front edge 27 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
