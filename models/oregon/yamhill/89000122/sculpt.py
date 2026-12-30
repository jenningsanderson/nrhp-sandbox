#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000122 Kershaw, Dr. Andrew, House, Willamina -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Colonial Revival 2st hip-roof rectangular volume, 1.5st rear gabled wing, drop siding, wrap porch square posts+balustrade, hip dormers, oval leaded window, polygonal bay; photo front/side
# Footprint-rooted on Overture GERS 32aa6f02-4add-4670-8e30-88e2ac0d7b81 (queue area 179 m2, height 4.509734630584717, floors None, score 34.7). Front edge 1 (17.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'32aa6f02-4add-4670-8e30-88e2ac0d7b81','version':2,
  'outline':[[-123.481534,45.080493],[-123.481656,45.080458],[-123.481573,45.080314],[-123.481451,45.080349],[-123.481534,45.080493]]},
]
footprints.use(FOOTPRINTS, name='Kershaw, Dr. Andrew, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='89000122'; AZ=-98; EAVE=6.4; TOTAL=9.2; FRONT=1
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.38, 0.34, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,3,0.85,2.40,w=0.95,arch=False)  # edge 0 L=10.3m floor0
panels(b,0,3,3.75,5.30,w=0.95,arch=False)  # edge 0 L=10.3m floor1
panels(b,1,5,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 1 L=17.2m floor0
panels(b,1,5,3.75,5.30,w=0.95,arch=False)  # edge 1 L=17.2m floor1
panels(b,2,3,0.85,2.40,w=0.95,arch=False)  # edge 2 L=10.3m floor0
panels(b,2,3,3.75,5.30,w=0.95,arch=False)  # edge 2 L=10.3m floor1
panels(b,3,5,0.85,2.40,w=0.95,arch=False)  # edge 3 L=17.2m floor0
panels(b,3,5,3.75,5.30,w=0.95,arch=False)  # edge 3 L=17.2m floor1
porch_cols(b,FRONT,width_frac=0.85,h=3.0,depth=2.0,ncols=5); bay(b,FRONT,t=0.82,w=2.6,depth=0.9,h0=0.3,h1=2.80); bay(b,FRONT,t=0.82,w=2.6,depth=0.9,h0=3.30,h1=5.8)  # reviewer: bay glass slab split per story  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
# reviewer: single gablet replaced by bilateral dormers; chimney_at(b,b.cx,b.cy,9.8)
# Independent reviewer fix (tranche29, separate agent): bay glass slab split per story; bilateral hip dormers + oval window (Sec7 SE facade), azimuth to facade
gablet(b,FRONT,t=0.28,w=1.7,h0=6.2,h=8.4); gablet(b,FRONT,t=0.72,w=1.7,h0=6.2,h=8.4); arch_front(b,FRONT,t=0.5,w=0.9,h0=4.6,h1=5.9)
finish(b,EAVE,TOTAL,['Colonial Revival 2st hip-roof rectangular volume, 1.5st rear gabled wing, drop siding, wrap porch square posts+balustrade, hip dormers, oval leaded window, polygonal bay; photo front/side','Queue footprint 179m2 height 4.509734630584717 floors None score 34.7 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
