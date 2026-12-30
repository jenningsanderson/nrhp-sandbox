#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001522 Hall--Chaney House, Milwaukie -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Mediterranean 2.5st beige stucco red clay tile roof, central stair tower, arched windows wrought-iron balconies, irregular wings; photo stucco tile roofs tower
# Footprint-rooted on Overture GERS b844b87c-adc6-4aec-863c-c9cfb7f8f5f6 (queue area 360 m2, height 9.2, floors None, score 34.0). Front edge 14 (15.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b844b87c-adc6-4aec-863c-c9cfb7f8f5f6','version':1,
  'outline':[[-122.6467984,45.448946],[-122.646793,45.4489862],[-122.6468098,45.4489878],[-122.6467961,45.4490694],[-122.6468854,45.4490765],[-122.6468934,45.4490303],[-122.6468878,45.4490295],[-122.6468935,45.4489951],[-122.6468879,45.4489942],[-122.6468924,45.4489667],[-122.6469008,45.4489675],[-122.6469018,45.4489577],[-122.6469171,45.4489584],[-122.6469248,45.4489035],[-122.6469136,45.4489027],[-122.6469349,45.4487662],[-122.6468774,45.4487174],[-122.6467985,45.4487629],[-122.6467908,45.4488169],[-122.6467671,45.4488154],[-122.6467521,45.4488235],[-122.6467476,45.4488529],[-122.6467591,45.4488615],[-122.6467828,45.448864],[-122.6467751,45.448918],[-122.6467933,45.4489196],[-122.6467886,45.4489442],[-122.6467984,45.448946]]},
]
footprints.use(FOOTPRINTS, name='Hall--Chaney House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88001522'; AZ=-126; EAVE=7.0; TOTAL=10.6; FRONT=14
b=B(REF,wall=(0.88, 0.8, 0.68),roof=(0.62, 0.34, 0.26),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,1,0.85,2.40,w=0.95,arch=True)  # edge 0 L=4.5m floor0
panels(b,0,1,4.05,5.60,w=0.95,arch=True)  # edge 0 L=4.5m floor1
panels(b,2,3,0.85,2.40,w=0.95,arch=True)  # edge 2 L=9.1m floor0
panels(b,2,3,4.05,5.60,w=0.95,arch=True)  # edge 2 L=9.1m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=True)  # edge 3 L=7.0m floor0
panels(b,3,2,4.05,5.60,w=0.95,arch=True)  # edge 3 L=7.0m floor1
panels(b,4,2,0.85,2.40,w=0.95,arch=True)  # edge 4 L=5.1m floor0
panels(b,4,2,4.05,5.60,w=0.95,arch=True)  # edge 4 L=5.1m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=True)  # edge 6 L=3.8m floor0
panels(b,6,1,4.05,5.60,w=0.95,arch=True)  # edge 6 L=3.8m floor1
panels(b,8,1,0.85,2.40,w=0.95,arch=True)  # edge 8 L=3.1m floor0
panels(b,8,1,4.05,5.60,w=0.95,arch=True)  # edge 8 L=3.1m floor1
panels(b,12,2,0.85,2.40,w=0.95,arch=True)  # edge 12 L=6.1m floor0
panels(b,12,2,4.05,5.60,w=0.95,arch=True)  # edge 12 L=6.1m floor1
panels(b,14,4,0.85,2.40,w=0.95,arch=True,door_at=2)  # edge 14 L=15.2m floor0
panels(b,14,4,4.05,5.60,w=0.95,arch=True)  # edge 14 L=15.2m floor1
panels(b,15,2,0.85,2.40,w=0.95,arch=True)  # edge 15 L=7.0m floor0
panels(b,15,2,4.05,5.60,w=0.95,arch=True)  # edge 15 L=7.0m floor1
panels(b,16,2,0.85,2.40,w=0.95,arch=True)  # edge 16 L=8.0m floor0
panels(b,16,2,4.05,5.60,w=0.95,arch=True)  # edge 16 L=8.0m floor1
panels(b,17,2,0.85,2.40,w=0.95,arch=True)  # edge 17 L=6.0m floor0
panels(b,17,2,4.05,5.60,w=0.95,arch=True)  # edge 17 L=6.0m floor1
panels(b,20,1,0.85,2.40,w=0.95,arch=True)  # edge 20 L=3.3m floor0
panels(b,20,1,4.05,5.60,w=0.95,arch=True)  # edge 20 L=3.3m floor1
panels(b,23,2,0.85,2.40,w=0.95,arch=True)  # edge 23 L=6.0m floor0
panels(b,23,2,4.05,5.60,w=0.95,arch=True)  # edge 23 L=6.0m floor1
panels(b,25,1,0.85,2.40,w=0.95,arch=True)  # edge 25 L=2.7m floor0
panels(b,25,1,4.05,5.60,w=0.95,arch=True)  # edge 25 L=2.7m floor1
turret(b,b.cx,b.cy+2,r=2.4,h=10.8,spire=2.6); arch_front(b,FRONT,t=0.5,w=3.0,h0=0.1,h1=4.0)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised bay feature(s) from Section 7/photo
# reviewer: accent slab removed; chimney_at(b,b.cx-6,b.cy,11.2)
# Independent reviewer fix (tranche29, separate agent): central polygonal stair tower kept, tall arched tower window added (Sec7), accent bay slab removed, azimuth to west front
arch_front(b,FRONT,t=0.42,w=1.4,h0=0.1,h1=7.6)
finish(b,EAVE,TOTAL,['Mediterranean 2.5st beige stucco red clay tile roof, central stair tower, arched windows wrought-iron balconies, irregular wings; photo stucco tile roofs tower','Queue footprint 360m2 height 9.2 floors None score 34.0 front edge 14'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
