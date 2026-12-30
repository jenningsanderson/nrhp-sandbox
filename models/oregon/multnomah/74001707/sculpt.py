#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001707 First National Bank, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1916 First National Bank Neo-Classical Greek Doric marble 100x100ft square 2 storeys+basement, pediment on 4 columns 5th Ave, entablature/cornice anthemion lion masks Stark piers, triglyph frieze, set-back attic skylight storey flat roof; photo colonnade pediment marble block
# Footprint-rooted on Overture GERS 48f0acf4-6662-49bb-8a68-d297b4bf2763 (queue area 960 m2, height 26.0, floors None, score 45.0). Front edge 0 (W, 30.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'48f0acf4-6662-49bb-8a68-d297b4bf2763','version':1,
  'outline':[[-122.6770583,45.5208698],[-122.6772007,45.5206087],[-122.6768308,45.5205096],[-122.6766884,45.5207707],[-122.6770583,45.5208698]]},
]
footprints.use(FOOTPRINTS, name='First National Bank')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='74001707'; AZ=270; EAVE=15.8; TOTAL=18.6; FRONT=0
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.55, 0.52, 0.48),trim=(0.96, 0.94, 0.9),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,9,0.85,4.96,w=0.95,arch=False,door_at=4)  # edge 0 L=30.9m floor0
panels(b,0,9,8.75,12.86,w=0.95,arch=False,door_at=None)  # edge 0 L=30.9m floor1
panels(b,1,9,0.85,4.96,w=0.95,arch=False,door_at=None)  # edge 1 L=30.9m floor0
panels(b,1,9,8.75,12.86,w=0.95,arch=False,door_at=None)  # edge 1 L=30.9m floor1
panels(b,2,9,0.85,4.96,w=0.95,arch=False,door_at=None)  # edge 2 L=30.9m floor0
panels(b,2,9,8.75,12.86,w=0.95,arch=False,door_at=None)  # edge 2 L=30.9m floor1
panels(b,3,9,0.85,4.96,w=0.95,arch=False,door_at=None)  # edge 3 L=30.9m floor0
panels(b,3,9,8.75,12.86,w=0.95,arch=False,door_at=None)  # edge 3 L=30.9m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.62,h=13.6,depth=2.2,ncols=4)
band2(b,13.8,15.6,'trim',0.30)
belvedere(b,b.cx,b.cy,w=10.0,d=10.0,h0=15.9,h=17.6)
gablet(b,FRONT,t=0.5,w=18.0,h0=13.8,h=17.8)  # render1 fix: broad pediment over 5th Ave colonnade was absent
# Independent reviewer fix (tranche27, separate agent): pediment widened/lowered to colonnade scale (tiny in render2), columns raised to entablature, attic skylight storey reduced
finish(b,EAVE,TOTAL,['1916 First National Bank Neo-Classical Greek Doric marble 100x100ft square 2 storeys+basement, pediment on 4 columns 5th Ave, entablature/cornice anthemion lion masks Stark piers, triglyph frieze, set-back attic skylight storey flat roof; photo colonnade pediment marble block','Queue footprint 960m2 height 26.0 floors None score 45.0 front edge 0 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
