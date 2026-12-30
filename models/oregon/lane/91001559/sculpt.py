#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001559 Methodist Episcopal Church of Goshen, Goshen -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Late Gothic T-plan church weatherboard, steep intersecting gables composition shingle, lancets every elevation rose window each gable end, enclosed east porch at wing intersection, brick/shingle basement; photo east
# Footprint-rooted on Overture GERS f60ffb0c-78ce-4a9b-86b4-39ad0df9ab13 (queue area 94 m2, height 3.9077084064483643, floors None, score 34.0). Front edge 2 (89deg, 7.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f60ffb0c-78ce-4a9b-86b4-39ad0df9ab13','version':2,
  'outline':[[-123.011713,43.9957138],[-123.0117117,43.9956424],[-123.0115642,43.9956438],[-123.0115655,43.9957152],[-123.011713,43.9957138]]},
]
footprints.use(FOOTPRINTS, name='Methodist Episcopal Church of Goshen')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='91001559'; AZ=66; EAVE=4.8; TOTAL=9.0; FRONT=2
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.38, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.8,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,2,0.6,1.6,w=1.25,arch=True,door_at=None)  # edge 0 L=7.9m floor0
panels(b,0,2,2.2,4.2,w=1.25,arch=True,door_at=None)  # edge 0 L=7.9m floor1
panels(b,1,3,0.6,1.6,w=1.25,arch=True,door_at=None)  # edge 1 L=11.8m floor0
panels(b,1,3,2.2,4.2,w=1.25,arch=True,door_at=None)  # edge 1 L=11.8m floor1
panels(b,2,2,0.6,1.6,w=1.25,arch=True,door_at=1)  # edge 2 L=7.9m floor0
panels(b,2,2,2.2,4.2,w=1.25,arch=True,door_at=None)  # edge 2 L=7.9m floor1
panels(b,3,3,0.6,1.6,w=1.25,arch=True,door_at=None)  # edge 3 L=11.8m floor0
panels(b,3,3,2.2,4.2,w=1.25,arch=True,door_at=None)  # edge 3 L=11.8m floor1
# bespoke features from nomination/photo: Late Gothic T-plan church weatherboard, steep intersecting gables composition shingle, lancets every elevation rose window each gable end, enclosed east porch at wing intersection, brick/shingle basement
porch_cols(b,FRONT,width_frac=0.35,h=2.8,depth=1.6,ncols=3)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=3.2,h0=4.6,h=9.0)
gablet(b,FRONT,t=0.5,w=3.2,h0=4.6,h=9.0)
# independent reviewer (tranche26, did not sculpt): rose window added to east gable (Sec7: rose in each gable end), enclosed porch retained, azimuth to east front
arch_front(b,FRONT,t=0.5,w=1.25,h0=5.6,h1=7.3,mat='trim')  # rose window, east gable end
finish(b,EAVE,TOTAL,['Late Gothic T-plan church weatherboard, steep intersecting gables composition shingle, lancets every elevation rose window each gable end, enclosed east porch at wing intersection, brick/shingle basement; photo east','Queue footprint 94m2 height 3.9077084064483643 floors None score 34.0 front edge 2 (89deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
