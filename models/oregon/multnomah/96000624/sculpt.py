#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000624 Olson, August, House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1910 Olson Arts-Crafts 2st three siding bands bevel/stucco/shingle to gable peaks, open-timber entry porch gable wide bargeboards clinker-brick/river-rock columns, Chicago windows paired 12/1 above, wide open eaves purlins winged gables, clinker chimney; photo front porch Chicago windows
# Footprint-rooted on Overture GERS 584860e2-0a48-445b-9a8e-d5bab7bf6adb (queue area 227 m2, height 8.9, floors 2, score 45.0). Front edge 5 (E, 5.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'584860e2-0a48-445b-9a8e-d5bab7bf6adb','version':1,
  'outline':[[-122.647749,45.5407362],[-122.647701,45.5407363],[-122.6477007,45.5406675],[-122.6475386,45.5406679],[-122.6475388,45.5407072],[-122.6475123,45.5407073],[-122.6475126,45.540758],[-122.6475371,45.5407579],[-122.6475373,45.5408013],[-122.6477493,45.5408008],[-122.647749,45.5407362]]},
]
footprints.use(FOOTPRINTS, name='Olson, August, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96000624'; AZ=90; EAVE=6.6; TOTAL=9.6; FRONT=5
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,1,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 0 L=3.7m floor0
panels(b,0,1,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 0 L=3.7m floor1
panels(b,1,2,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 1 L=7.6m floor0
panels(b,1,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 1 L=7.6m floor1
panels(b,2,4,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 2 L=12.6m floor0
panels(b,2,4,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 2 L=12.6m floor1
panels(b,3,1,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 3 L=4.3m floor0
panels(b,3,1,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 3 L=4.3m floor1
panels(b,5,2,0.85,2.57,w=0.95,arch=False,door_at=1)  # edge 5 L=5.6m floor0
panels(b,5,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 5 L=5.6m floor1
panels(b,7,1,0.85,2.57,w=1.25,arch=False,door_at=None)  # edge 7 L=4.8m floor0
panels(b,7,1,4.15,5.87,w=1.25,arch=False,door_at=None)  # edge 7 L=4.8m floor1
panels(b,8,5,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 8 L=16.5m floor0
panels(b,8,5,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 8 L=16.5m floor1
panels(b,9,2,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 9 L=7.1m floor0
panels(b,9,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 9 L=7.1m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.98,h=3.1,depth=1.8,ncols=3)
gablet(b,FRONT,t=0.5,w=4.6,h0=6.0,h=9.8)
band2(b,2.1,2.35,'trim',0.12)
band2(b,4.3,4.55,'trim',0.12)
chimney_at(b,4.0,-5.0,10.0,s=1.2)  # render1 fix: clinker-brick/river-rock chimney
# Independent reviewer fix (tranche27, separate agent): east cross-gable enlarged/raised out of roof slope, Chicago window bays added, clinker chimney moved to SE corner and enlarged
bay(b,FRONT,t=0.15,w=1.6,depth=0.5,h0=0.8,h1=2.9)  # reviewer: Chicago window bay flanking entry (Sec7/photo)
bay(b,FRONT,t=0.85,w=1.6,depth=0.5,h0=0.8,h1=2.9)  # reviewer: Chicago window bay flanking entry (Sec7/photo)
finish(b,EAVE,TOTAL,['1910 Olson Arts-Crafts 2st three siding bands bevel/stucco/shingle to gable peaks, open-timber entry porch gable wide bargeboards clinker-brick/river-rock columns, Chicago windows paired 12/1 above, wide open eaves purlins winged gables, clinker chimney; photo front porch Chicago windows','Queue footprint 227m2 height 8.9 floors 2 score 45.0 front edge 5 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
