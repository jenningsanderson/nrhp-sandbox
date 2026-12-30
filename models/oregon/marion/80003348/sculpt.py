#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003348 Adolph Block, Salem -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st High Victorian Italianate Adolph Block 75x80ft, 3 stores + stair bay, cast-iron shopfronts, segmental/round-arch 2nd windows, bracketed cornice, pedimented crest ball finials; historic north front
# Footprint-rooted on Overture GERS 5b63e470-db3e-4429-83b7-1eeeafd37003 (queue area 301 m2, height None, floors 2, score 76.4). Front edge 0 (N, 7.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'5b63e470-db3e-4429-83b7-1eeeafd37003','version':1,
  'outline':[[-123.0393364,44.9399735],[-123.0394224,44.939995],[-123.0395994,44.9396407],[-123.0395134,44.9396191],[-123.0393364,44.9399735]]},
]
footprints.use(FOOTPRINTS, name='Adolph Block')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003348'; AZ=215; EAVE=8.6; TOTAL=10.2; FRONT=0
b=B(REF,wall=(0.58, 0.36, 0.28),roof=(0.42, 0.39, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,2,0.85,2.75,w=1.35,arch=False,door_at=1)  # edge 0 L=7.2m floor0
panels(b,0,2,5.15,7.05,w=0.95,arch=False,door_at=None)  # edge 0 L=7.2m floor1
panels(b,1,11,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=41.6m floor0
panels(b,1,11,5.15,7.05,w=0.95,arch=False,door_at=None)  # edge 1 L=41.6m floor1
panels(b,2,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor0
panels(b,2,2,5.15,7.05,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor1
panels(b,3,11,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=41.6m floor0
panels(b,3,11,5.15,7.05,w=0.95,arch=False,door_at=None)  # edge 3 L=41.6m floor1
# render1 fix: arched upper windows/crest added; strip held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
# reviewer: floating awning removed
arch_front(b,FRONT,t=0.5,w=2.20,h0=0.15,h1=3.80)
band2(b,8.05,8.48,'trim',0.20)
band2(b,4.12,4.48,'accent',0.16)
gablet(b,FRONT,t=0.5,w=3.45,h0=7.90,h=10.55)
# Independent reviewer fix (tranche25, separate agent): held confirmed; floating awning removed, arch reduced, crest ball finials
b.box('trim',3.5,16.3,10.55,11.15,0.55,0.55)  # reviewer: crest ball finial (approx front crest)
b.box('trim',6.3,15.4,10.55,11.15,0.55,0.55)
finish(b,EAVE,TOTAL,['2st High Victorian Italianate Adolph Block 75x80ft, 3 stores + stair bay, cast-iron shopfronts, segmental/round-arch 2nd windows, bracketed cornice, pedimented crest ball finials; historic north front','Queue footprint 301m2 height None floors 2 score 76.4 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged party-wall mass needs rematch'],materials=None,held=True,held_reason='Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged party-wall mass needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
