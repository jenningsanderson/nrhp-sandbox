#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88000080 Bertram, Henry, Sr., House, Dayton -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Queen Anne-Eastlake 2.5-story main 36x30ft, steep shingle hip lateral gables, symmetrical north facade twin polygonal bays fancywork central entry, rear ell/porches; footprint 270m2/19x29m merged beyond main+ell
# Footprint-rooted on Overture GERS 95bf9b11-0c42-4a92-bd17-0e7a40c513c9 (queue area 270 m2, height 6.010039329528809, floors None, score 46.2). Front edge 1 (345deg, 12.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'95bf9b11-0c42-4a92-bd17-0e7a40c513c9','version':4,
  'outline':[[-123.0859765,45.2141902],[-123.0860696,45.2142796],[-123.086197,45.2142138],[-123.0861245,45.2141442],[-123.0861399,45.2141362],[-123.0861236,45.2141206],[-123.0861675,45.2140979],[-123.0861152,45.2140477],[-123.0860792,45.2140663],[-123.0860315,45.2140206],[-123.0859599,45.2140576],[-123.0860555,45.2141494],[-123.0859765,45.2141902]]},
]
footprints.use(FOOTPRINTS, name='Bertram, Henry, Sr., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88000080'; AZ=191; EAVE=7.0; TOTAL=11.4; FRONT=1
b=B(REF,wall=(0.84, 0.78, 0.66),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.8,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,4,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 0 L=12.3m floor0
panels(b,0,4,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 0 L=12.3m floor1
panels(b,1,4,0.9,2.6,w=0.95,arch=False,door_at=2)  # edge 1 L=12.4m floor0
panels(b,1,4,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 1 L=12.4m floor1
panels(b,2,3,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 2 L=9.6m floor0
panels(b,2,3,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 2 L=9.6m floor1
panels(b,5,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 5 L=4.3m floor0
panels(b,5,1,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 5 L=4.3m floor1
panels(b,6,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 6 L=6.9m floor0
panels(b,6,2,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 6 L=6.9m floor1
panels(b,7,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 7 L=3.5m floor0
panels(b,7,1,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 7 L=3.5m floor1
panels(b,8,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 8 L=6.3m floor0
panels(b,8,2,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 8 L=6.3m floor1
panels(b,9,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 9 L=6.9m floor0
panels(b,9,2,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 9 L=6.9m floor1
panels(b,10,4,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 10 L=12.6m floor0
panels(b,10,4,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 10 L=12.6m floor1
panels(b,11,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 11 L=7.7m floor0
panels(b,11,2,4.0,5.8,w=0.95,arch=False,door_at=None)  # edge 11 L=7.7m floor1
# bespoke features from nomination/photo: Queen Anne-Eastlake 2.5-story main 36x30ft, steep shingle hip lateral gables, symmetrical north facade twin polygonal bays fancywork central entry, rear ell/porches
bay(b,FRONT,t=0.2,w=2.7,depth=0.95,h0=0.3,h1=3.2); bay(b,FRONT,t=0.2,w=2.7,depth=0.95,h0=3.55,h1=6.6); bay(b,FRONT,t=0.8,w=2.7,depth=0.95,h0=0.3,h1=3.2); bay(b,FRONT,t=0.8,w=2.7,depth=0.95,h0=3.55,h1=6.6); porch_cols(b,FRONT,width_frac=0.35,h=3.2,depth=1.9,ncols=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.2,w=3.2,h0=6.4,h=10.2); gablet(b,FRONT,t=0.8,w=3.2,h0=6.4,h=10.2); chimney_at(b,b.cx,b.cy-3,11.4)
gablet(b,FRONT,t=0.2,w=3.2,h0=6.4,h=10.2); gablet(b,FRONT,t=0.8,w=3.2,h0=6.4,h=10.2); chimney_at(b,b.cx,b.cy-3,11.4)
# independent reviewer (tranche26, did not sculpt): twin polygonal bays narrowed, chimney total corrected, azimuth to north facade; held confirmed (270m2 vs 36x30ft main volume)
finish(b,EAVE,TOTAL,['Queen Anne-Eastlake 2.5-story main 36x30ft, steep shingle hip lateral gables, symmetrical north facade twin polygonal bays fancywork central entry, rear ell/porches; footprint 270m2/19x29m merged beyond main+ell','Queue footprint 270m2 height 6.010039329528809 floors None score 46.2 front edge 1 (345deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches'],materials=None,held=True,held_reason='footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches',mismatch='footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
