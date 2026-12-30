#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000780 Aegerter, David and Maggie, Barn, Scio -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1915 gambrel-roof barn 38x48ft end-opening, drop siding, metal roof (orig wood shingle), hay hood north, circular gable ornaments in photo, 5 west/4 east windows; footprint 73m2 fragment
# Footprint-rooted on Overture GERS 2e89e973-81de-4dbb-be31-9817b0e5d026 (queue area 73 m2, height 2.9268641471862793, floors None, score 45.0). Front edge 2 (2deg, 6.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2e89e973-81de-4dbb-be31-9817b0e5d026','version':4,
  'outline':[[-122.7438292,44.7481533],[-122.7437424,44.7481514],[-122.7437383,44.7482466],[-122.7438251,44.7482485],[-122.7438292,44.7481533]]},
]
footprints.use(FOOTPRINTS, name='Aegerter, David and Maggie, Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='99000780'; AZ=153; EAVE=4.0; TOTAL=8.9; FRONT=2
b=B(REF,wall=(0.52, 0.36, 0.28),roof=(0.62, 0.63, 0.64),trim=(0.88, 0.85, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.8,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,2,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 0 L=6.9m floor0
panels(b,0,2,2.9,3.8,w=0.95,arch=False,door_at=None)  # edge 0 L=6.9m floor1
panels(b,1,3,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 1 L=10.5m floor0
panels(b,1,3,2.9,3.8,w=0.95,arch=False,door_at=None)  # edge 1 L=10.5m floor1
panels(b,2,2,1.0,2.2,w=0.95,arch=False,door_at=1)  # edge 2 L=6.9m floor0
panels(b,2,2,2.9,3.8,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor1
panels(b,3,3,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor0
panels(b,3,3,2.9,3.8,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor1
# bespoke features from nomination/photo: 1915 gambrel-roof barn 38x48ft end-opening, drop siding, metal roof (orig wood shingle), hay hood north, circular gable ornaments in photo, 5 west/4 east windows
arch_front(b,FRONT,t=0.5,w=3.4,h0=0.1,h1=3.6,mat='trim')
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=2.2,h0=4.6,h=8.9)
gablet(b,FRONT,t=0.5,w=2.2,h0=4.6,h=8.9)
# independent reviewer (tranche26, did not sculpt): hay hood added, gambrel end retained, azimuth to north end; held confirmed (73m2 fragment vs 38x48ft barn)
b.box('trim',b.cx,b.cy+4.6,5.6,7.4,2.2,1.2)  # hay hood, north gable
finish(b,EAVE,TOTAL,['1915 gambrel-roof barn 38x48ft end-opening, drop siding, metal roof (orig wood shingle), hay hood north, circular gable ornaments in photo, 5 west/4 east windows; footprint 73m2 fragment','Queue footprint 73m2 height 2.9268641471862793 floors None score 45.0 front edge 2 (2deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)'],materials=None,held=True,held_reason='footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)',mismatch='footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
