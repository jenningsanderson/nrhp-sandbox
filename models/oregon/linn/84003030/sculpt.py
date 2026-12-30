#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003030 First Evangelical Church of Albany, Albany -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Rectangular steep-gable church shiplap, boxed raking cornice paneled cornerboards, 4/4 windows pedimented moldings, bullseye + Gothic arched front openings, steeple removed 1908; historic photo north front
# Footprint-rooted on Overture GERS e4e3d484-f798-4355-b9be-ff5a98ec4fa1 (queue area 206 m2, height 4.537694931030273, floors None, score 34.3). Front edge 7 (351deg, 10.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e4e3d484-f798-4355-b9be-ff5a98ec4fa1','version':2,
  'outline':[[-123.115565,44.6272847],[-123.1155275,44.6271205],[-123.1154862,44.6271253],[-123.1154829,44.627111],[-123.1154349,44.6271166],[-123.1154382,44.6271309],[-123.1153927,44.6271361],[-123.1154303,44.6273003],[-123.115565,44.6272847]]},
]
footprints.use(FOOTPRINTS, name='First Evangelical Church of Albany')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='84003030'; AZ=164; EAVE=5.0; TOTAL=9.4; FRONT=7
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.44, 0.4, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,9.2,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,5,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 0 L=18.4m floor0
panels(b,1,1,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 1 L=3.3m floor0
panels(b,3,1,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 3 L=3.9m floor0
panels(b,5,1,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 5 L=3.7m floor0
panels(b,6,5,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 6 L=18.4m floor0
panels(b,7,3,1.3,3.8,w=1.25,arch=True,door_at=1)  # edge 7 L=10.8m floor0
# bespoke features from nomination/photo: Rectangular steep-gable church shiplap, boxed raking cornice paneled cornerboards, 4/4 windows pedimented moldings, bullseye + Gothic arched front openings, steeple removed 1908
arch_front(b,FRONT,t=0.5,w=1.7,h0=0.1,h1=3.6)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=3.0,h0=4.8,h=9.4)
gablet(b,FRONT,t=0.5,w=3.0,h0=4.8,h=9.4)
# independent reviewer (tranche26, did not sculpt): azimuth to north front (bullseye/Gothic openings; steeple removed 1908, none modelled), total to gable
finish(b,EAVE,TOTAL,['Rectangular steep-gable church shiplap, boxed raking cornice paneled cornerboards, 4/4 windows pedimented moldings, bullseye + Gothic arched front openings, steeple removed 1908; historic photo north front','Queue footprint 206m2 height 4.537694931030273 floors None score 34.3 front edge 7 (351deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
