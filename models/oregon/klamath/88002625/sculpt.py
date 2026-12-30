#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88002625 Comfort Station No. 72, Crater Lake -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Rustic stone/wood 1.5-story comfort station 18x26-4ft, steep shake gable, board-batten gable ends, ribbon windows; photo S with cafeteria behind; footprint same 676m2 GERS as No.68 merged lodge
# Footprint-rooted on Overture GERS 6050f7a4-d947-46c2-9231-200d023c9643 (queue area 676 m2, height 11.810019493103027, floors None, score 40.0). Front edge 6 (179deg, 6.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6050f7a4-d947-46c2-9231-200d023c9643','version':2,
  'outline':[[-122.1469809,42.9111083],[-122.1470045,42.9110969],[-122.1469942,42.9110854],[-122.1469956,42.9110847],[-122.1469538,42.9110384],[-122.1469392,42.9110222],[-122.146915,42.9110339],[-122.1468236,42.9109325],[-122.1467621,42.9109621],[-122.1467065,42.9109041],[-122.1466872,42.9108454],[-122.146631,42.9108516],[-122.1466577,42.9109175],[-122.1467142,42.9109821],[-122.1466879,42.9109982],[-122.1467274,42.911042],[-122.1465494,42.9111282],[-122.1466573,42.9112477],[-122.1468503,42.9111543],[-122.1468611,42.9111664],[-122.1469809,42.9111083]]},
]
footprints.use(FOOTPRINTS, name='Comfort Station No. 72')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88002625'; AZ=8; EAVE=3.0; TOTAL=6.8; FRONT=6
b=B(REF,wall=(0.58, 0.54, 0.48),roof=(0.48, 0.4, 0.3),trim=(0.72, 0.62, 0.48),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,6.2,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,2,2,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 2 L=6.2m floor0
panels(b,5,4,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 5 L=13.5m floor0
panels(b,6,2,1.1,2.2,w=0.95,arch=False,door_at=1)  # edge 6 L=6.0m floor0
panels(b,7,2,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 7 L=7.9m floor0
panels(b,8,2,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 8 L=6.7m floor0
panels(b,9,1,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 9 L=4.6m floor0
panels(b,10,2,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 10 L=7.6m floor0
panels(b,11,2,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 11 L=8.5m floor0
panels(b,12,1,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 12 L=2.8m floor0
panels(b,13,2,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 13 L=5.8m floor0
panels(b,14,5,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 14 L=17.4m floor0
panels(b,15,5,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 15 L=15.9m floor0
panels(b,16,6,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 16 L=18.8m floor0
panels(b,18,3,1.1,2.2,w=0.95,arch=False,door_at=None)  # edge 18 L=11.7m floor0
# bespoke features from nomination/photo: Rustic stone/wood 1.5-story comfort station 18x26-4ft, steep shake gable, board-batten gable ends, ribbon windows
band(b,0.0,1.7,'stone',0.12); gablet(b,FRONT,t=0.5,w=3.2,h0=2.8,h=6.4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- chimney_at(b,b.cx,b.cy,6.8,mat='stone',s=0.8)
chimney_at(b,b.cx,b.cy,6.8,mat='stone',s=0.8)
# independent reviewer (tranche26, did not sculpt): azimuth to front; held confirmed (same 676m2 GERS as No.68 vs 18x26-4ft station; packet shared, last-written by this ref)
finish(b,EAVE,TOTAL,['Rustic stone/wood 1.5-story comfort station 18x26-4ft, steep shake gable, board-batten gable ends, ribbon windows; photo S with cafeteria behind; footprint same 676m2 GERS as No.68 merged lodge','Queue footprint 676m2 height 11.810019493103027 floors None score 40.0 front edge 6 (179deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)'],materials=None,held=True,held_reason='footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)',mismatch='footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
