#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001712 St. John's Episcopal Church, Portland -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Simple rectangle church 18x42ft post-beam, medium gable boxed eaves, 3 lancets each nave side, vestibule tower arched louver round window, square belfry 4-sided spire; photo SE
# Footprint-rooted on Overture GERS 12a30ab5-b695-442e-ac96-f048b52086ad (queue area 90 m2, height 7.5, floors 1, score 34.7). Front edge 0 (139deg, 7.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'12a30ab5-b695-442e-ac96-f048b52086ad','version':1,
  'outline':[[-122.661421,45.4652805],[-122.6613509,45.4652323],[-122.6613016,45.4652719],[-122.6614125,45.4653476],[-122.6614644,45.4653103],[-122.6614595,45.4653069],[-122.6614994,45.4652791],[-122.6614616,45.4652522],[-122.661421,45.4652805]]},
]
footprints.use(FOOTPRINTS, name="St. John's Episcopal Church")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='74001712'; AZ=291; EAVE=4.4; TOTAL=12.8; FRONT=0
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.44, 0.4, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,7.4,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,2,1.3,3.6,w=1.25,arch=True,door_at=1)  # edge 0 L=7.6m floor0
panels(b,1,2,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 1 L=5.8m floor0
panels(b,2,4,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 2 L=12.0m floor0
panels(b,3,2,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 3 L=5.8m floor0
panels(b,5,1,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 5 L=4.4m floor0
panels(b,6,1,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 6 L=4.2m floor0
panels(b,7,1,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 7 L=4.5m floor0
# bespoke features from nomination/photo: Simple rectangle church 18x42ft post-beam, medium gable boxed eaves, 3 lancets each nave side, vestibule tower arched louver round window, square belfry 4-sided spire
_a,_c=b.edges()[FRONT]; turret(b,(_a[0]+_c[0])/2,(_a[1]+_c[1])/2,r=1.35,h=8.2,spire=4.6,n=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- arch_front(b,FRONT,t=0.5,w=1.9,h0=0.1,h1=3.4)
arch_front(b,FRONT,t=0.5,w=1.9,h0=0.1,h1=3.4)
# independent reviewer (tranche26, did not sculpt): vestibule tower/spire moved to front gable end (photo), total corrected to spire 12.8m (was 7.4), azimuth to front
finish(b,EAVE,TOTAL,['Simple rectangle church 18x42ft post-beam, medium gable boxed eaves, 3 lancets each nave side, vestibule tower arched louver round window, square belfry 4-sided spire; photo SE','Queue footprint 90m2 height 7.5 floors 1 score 34.7 front edge 0 (139deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
