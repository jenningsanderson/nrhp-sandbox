#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000483 Lamson Ranch, Willamina -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: Lamson Ranch ensemble: 1880-83 Gothic Revival box-constructed main residence, c1850 hewn-frame barn+silo, worker residence, outhouse/orchard; photo weathered cross-gabled house + barn interior trusses
# Footprint-rooted on Overture GERS 03fdb4aa-db9f-4511-96fc-d12966571659 (queue area 259 m2, height 2.1001758575439453, floors None, score 45.0). Front edge 0 (E, 10.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'03fdb4aa-db9f-4511-96fc-d12966571659','version':2,
  'outline':[[-123.504881,45.080238],[-123.504884,45.080335],[-123.505188,45.080331],[-123.505185,45.080233],[-123.504881,45.080238]]},
]
footprints.use(FOOTPRINTS, name='Lamson Ranch')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='13000483'; AZ=90; EAVE=5.2; TOTAL=8.8; FRONT=0
b=B(REF,wall=(0.62, 0.56, 0.48),roof=(0.4, 0.36, 0.32),trim=(0.88, 0.84, 0.74),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,3,0.85,2.2,w=0.95,arch=False,door_at=1)  # edge 0 L=10.7m floor0
panels(b,0,3,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 0 L=10.7m floor1
panels(b,1,7,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 1 L=23.9m floor0
panels(b,1,7,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 1 L=23.9m floor1
panels(b,2,3,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor0
panels(b,2,3,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor1
panels(b,3,7,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 3 L=23.9m floor0
panels(b,3,7,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 3 L=23.9m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.42,h=2.7,depth=1.7,ncols=4)
gablet(b,FRONT,t=0.5,w=2.9,h0=5.0,h=8.6)
band2(b,0.0,0.6,'stone',0.12)
chimney_at(b,3.0,0.0,9.2,s=0.75)  # render1 fix: brick chimney
# Independent reviewer fix (tranche27, separate agent): held confirmed (identity/plan unresolved in 6-feature ensemble, not promoted); wall weathered, porch/gable reduced to photo scale
finish(b,EAVE,TOTAL,['Lamson Ranch ensemble: 1880-83 Gothic Revival box-constructed main residence, c1850 hewn-frame barn+silo, worker residence, outhouse/orchard; photo weathered cross-gabled house + barn interior trusses','Queue footprint 259m2 height 2.1001758575439453 floors None score 45.0 front edge 0 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 259m2 long rectangle 24.1x11.3m height2.1m does not match Gothic Revival main house photo/plan; likely barn/other ranch building in 6-feature ensemble; needs rematch'],materials=None,held=True,held_reason='Footprint 259m2 long rectangle 24.1x11.3m height2.1m does not match Gothic Revival main house photo/plan; likely barn/other ranch building in 6-feature ensemble; needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
