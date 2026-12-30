#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86001221 Foard, Martin, House, Astoria -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2.5st Queen Anne balloon-frame, hipped roof with gabled projections N/W/S, slanted bays, varied siding, recessed west porch balcony, shingled belt course; photo west/south
# Footprint-rooted on Overture GERS 53e19497-967c-4d3c-b1e3-b91eeef496dc (queue area 214 m2, height 6.487170219421387, floors 2, score 50.3). Front edge 3 (W, 7.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'53e19497-967c-4d3c-b1e3-b91eeef496dc','version':2,
  'outline':[[-123.8238489,46.1864829],[-123.8239097,46.1864785],[-123.8239042,46.1864415],[-123.823919,46.1864404],[-123.8239086,46.1863708],[-123.8237672,46.1863809],[-123.8237704,46.1864018],[-123.8237143,46.1864058],[-123.8237195,46.1864401],[-123.8236659,46.1864439],[-123.823674,46.1864987],[-123.823763,46.1864923],[-123.8237665,46.1865161],[-123.8238529,46.1865099],[-123.8238489,46.1864829]]},
]
footprints.use(FOOTPRINTS, name='Foard, Martin, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='86001221'; AZ=305; EAVE=6.4; TOTAL=10.4; FRONT=3
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.32, 0.3, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,1,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 0 L=4.7m floor0
panels(b,0,1,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 0 L=4.7m floor1
panels(b,0,1,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 0 L=4.7m floor2
panels(b,1,1,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 1 L=4.1m floor0
panels(b,1,1,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 1 L=4.1m floor1
panels(b,1,1,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 1 L=4.1m floor2
panels(b,3,2,0.85,2.20,w=0.95,arch=False,door_at=1)  # edge 3 L=7.7m floor0
panels(b,3,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 3 L=7.7m floor1
panels(b,3,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 3 L=7.7m floor2
panels(b,4,3,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 4 L=11.0m floor0
panels(b,4,3,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 4 L=11.0m floor1
panels(b,4,3,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 4 L=11.0m floor2
panels(b,6,1,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 6 L=4.3m floor0
panels(b,6,1,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 6 L=4.3m floor1
panels(b,6,1,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 6 L=4.3m floor2
panels(b,7,1,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 7 L=3.8m floor0
panels(b,7,1,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 7 L=3.8m floor1
panels(b,7,1,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 7 L=3.8m floor2
panels(b,8,1,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 8 L=4.2m floor0
panels(b,8,1,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 8 L=4.2m floor1
panels(b,8,1,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 8 L=4.2m floor2
panels(b,9,2,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 9 L=6.1m floor0
panels(b,9,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 9 L=6.1m floor1
panels(b,9,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 9 L=6.1m floor2
panels(b,10,2,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 10 L=6.9m floor0
panels(b,10,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 10 L=6.9m floor1
panels(b,10,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 10 L=6.9m floor2
panels(b,12,2,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 12 L=6.7m floor0
panels(b,12,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 12 L=6.7m floor1
panels(b,12,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 12 L=6.7m floor2
panels(b,13,1,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 13 L=3.0m floor0
panels(b,13,1,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 13 L=3.0m floor1
panels(b,13,1,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 13 L=3.0m floor2
# render1 fix: west gable projection missing; gablet, bay and belt band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.82,h=3.30,depth=2.1,ncols=5)
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=5.80)
gablet(b,FRONT,t=0.5,w=3.00,h0=5.80,h=10.75)
band2(b,6.45,6.88,'trim',0.20)
band2(b,3.30,3.75,'accent',0.16)  # reviewer: shingled belt course
# Independent reviewer fix (tranche25, separate agent): eave lowered, recessed west porch arches added, shingled belt course band at porch level, gable projection reduced
arch_front(b,FRONT,t=0.5,w=3.00,h0=0.15,h1=3.20)  # reviewer: arched recessed west porch openings (photo)
finish(b,EAVE,TOTAL,['2.5st Queen Anne balloon-frame, hipped roof with gabled projections N/W/S, slanted bays, varied siding, recessed west porch balcony, shingled belt course; photo west/south','Queue footprint 214m2 height 6.487170219421387 floors 2 score 50.3 front edge 3 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
