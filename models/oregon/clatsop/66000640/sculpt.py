#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 66000640 Fort Clatsop National Memorial, Astoria -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Reconstructed log fort 50ft square, two cabin rows around 20x48ft parade, wood shakes, cedar-plank chimneys; footprint 114m2 diamond is one fragment, not fort ensemble
# Footprint-rooted on Overture GERS f8a2882e-40ca-4c0e-92e3-12fc6ffb18a7 (queue area 114 m2, height None, floors None, score 53.0). Front edge 3 (315deg, 13.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f8a2882e-40ca-4c0e-92e3-12fc6ffb18a7','version':1,
  'outline':[[-123.8790981,46.1341463],[-123.8790222,46.1340938],[-123.8788962,46.1341811],[-123.8789721,46.1342337],[-123.8790981,46.1341463]]},
]
footprints.use(FOOTPRINTS, name='Fort Clatsop National Memorial')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='66000640'; AZ=200; EAVE=3.2; TOTAL=6.0; FRONT=3
b=B(REF,wall=(0.45, 0.34, 0.24),roof=(0.42, 0.36, 0.28),trim=(0.7, 0.6, 0.46),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,5.2,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,2,1.0,2.1,w=0.95,arch=False,door_at=None)  # edge 0 L=8.2m floor0
panels(b,1,4,1.0,2.1,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor0
panels(b,2,2,1.0,2.1,w=0.95,arch=False,door_at=None)  # edge 2 L=8.3m floor0
panels(b,3,4,1.0,2.1,w=0.95,arch=False,door_at=2)  # edge 3 L=13.7m floor0
# bespoke features from nomination/photo: Reconstructed log fort 50ft square, two cabin rows around 20x48ft parade, wood shakes, cedar-plank chimneys
band2(b,1.5,1.75,'trim',0.10); band2(b,2.6,2.85,'trim',0.10)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- chimney_at(b,b.cx,b.cy,6.0,mat='wall',s=0.9)
chimney_at(b,b.cx,b.cy,6.0,mat='wall',s=0.9)
# independent reviewer (tranche26, did not sculpt): spurious porch removed (log cabin row), log-course bands added; held confirmed (114m2 fragment vs 50ft-square fort ensemble)
finish(b,EAVE,TOTAL,['Reconstructed log fort 50ft square, two cabin rows around 20x48ft parade, wood shakes, cedar-plank chimneys; footprint 114m2 diamond is one fragment, not fort ensemble','Queue footprint 114m2 height None floors None score 53.0 front edge 3 (315deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted'],materials=None,held=True,held_reason='footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted',mismatch='footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
