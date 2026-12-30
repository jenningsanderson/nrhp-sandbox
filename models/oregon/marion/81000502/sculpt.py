#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000502 Bents, Frederick, House, Aurora -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1887 Queen Anne 2.5st wood frame + 2st ell, L-plan recessed corner entrance, intersecting pedimented gables, fish-scale shingle gables, projecting bay small border lights, recessed porch pediment turned columns spindle skirt, lunettes; photo W front bay+porch+gable
# Footprint-rooted on Overture GERS 784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29 (queue area 266 m2, height 3.969085693359375, floors None, score 45.0). Front edge 0 (W, 7.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29','version':5,
  'outline':[[-122.8087117,45.2502474],[-122.8087055,45.2501781],[-122.8083651,45.250193],[-122.8083743,45.2502975],[-122.8085226,45.250291],[-122.8085193,45.2502542],[-122.8085728,45.2502518],[-122.8085746,45.2502726],[-122.8086636,45.2502688],[-122.8086619,45.2502496],[-122.8087117,45.2502474]]},
]
footprints.use(FOOTPRINTS, name='Bents, Frederick, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000502'; AZ=270; EAVE=6.6; TOTAL=10.2; FRONT=0
b=B(REF,wall=(0.72, 0.66, 0.56),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,2,0.85,2.57,w=0.95,arch=False,door_at=1)  # edge 0 L=7.7m floor0
panels(b,0,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 0 L=7.7m floor1
panels(b,1,8,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 1 L=26.7m floor0
panels(b,1,8,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 1 L=26.7m floor1
panels(b,2,3,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 2 L=11.6m floor0
panels(b,2,3,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 2 L=11.6m floor1
panels(b,3,3,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 3 L=11.6m floor0
panels(b,3,3,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 3 L=11.6m floor1
panels(b,4,1,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 4 L=4.1m floor0
panels(b,4,1,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 4 L=4.1m floor1
panels(b,5,1,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 5 L=4.2m floor0
panels(b,5,1,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 5 L=4.2m floor1
panels(b,7,2,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 7 L=7.0m floor0
panels(b,7,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 7 L=7.0m floor1
panels(b,9,1,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 9 L=3.9m floor0
panels(b,9,1,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 9 L=3.9m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.30,w=2.5,depth=0.9,h0=0.3,h1=3.1)
porch_cols(b,FRONT,width_frac=0.38,h=3.0,depth=1.7,ncols=4,t_off=0.22)
gablet(b,FRONT,t=0.5,w=3.8,h0=6.4,h=10.3)
chimney_at(b,4.0,0.0,10.8,s=0.75)  # render1 fix: interior brick chimney
# Independent reviewer fix (tranche27, separate agent): front bay glass reduced to photo bay scale, recessed porch narrowed, pedimented front gable enlarged
finish(b,EAVE,TOTAL,['1887 Queen Anne 2.5st wood frame + 2st ell, L-plan recessed corner entrance, intersecting pedimented gables, fish-scale shingle gables, projecting bay small border lights, recessed porch pediment turned columns spindle skirt, lunettes; photo W front bay+porch+gable','Queue footprint 266m2 height 3.969085693359375 floors None score 45.0 front edge 0 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
