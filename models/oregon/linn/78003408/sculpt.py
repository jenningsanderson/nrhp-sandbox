#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78003408 Brown, John and Amelia, Farmhouse, Brownsville -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Italian Villa 2st cruciform farmhouse, 2st projecting front bay, veranda dentil entablature, polygonal east bay, bracketed cornices; photo north front
# Footprint-rooted on Overture GERS 7e500810-a307-45bb-b52c-528dcf07a3e2 (queue area 211 m2, height 6.240997791290283, floors None, score 34.6). Front edge 4 (11.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7e500810-a307-45bb-b52c-528dcf07a3e2','version':2,
  'outline':[[-122.9660315,44.3822123],[-122.9660335,44.382128],[-122.9659397,44.3821268],[-122.9659374,44.3822246],[-122.9658945,44.3822241],[-122.9658921,44.3823256],[-122.9659725,44.3823266],[-122.9659731,44.3823017],[-122.9660535,44.3823027],[-122.9660557,44.3822126],[-122.9660315,44.3822123]]},
]
footprints.use(FOOTPRINTS, name='Brown, John and Amelia, Farmhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='78003408'; AZ=59; EAVE=6.6; TOTAL=8.6; FRONT=4
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.34, 0.31, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,3,0.85,2.40,w=0.95,arch=False)  # edge 0 L=9.3m floor0
panels(b,0,3,3.85,5.40,w=0.95,arch=False)  # edge 0 L=9.3m floor1
panels(b,1,2,0.85,2.40,w=0.95,arch=False)  # edge 1 L=7.5m floor0
panels(b,1,2,3.85,5.40,w=0.95,arch=False)  # edge 1 L=7.5m floor1
panels(b,2,3,0.85,2.40,w=0.95,arch=False)  # edge 2 L=10.8m floor0
panels(b,2,3,3.85,5.40,w=0.95,arch=False)  # edge 2 L=10.8m floor1
panels(b,3,1,0.85,2.40,w=0.95,arch=False)  # edge 3 L=3.4m floor0
panels(b,3,1,3.85,5.40,w=0.95,arch=False)  # edge 3 L=3.4m floor1
panels(b,4,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 4 L=11.2m floor0
panels(b,4,3,3.85,5.40,w=0.95,arch=False)  # edge 4 L=11.2m floor1
panels(b,5,2,0.85,2.40,w=0.95,arch=False)  # edge 5 L=6.4m floor0
panels(b,5,2,3.85,5.40,w=0.95,arch=False)  # edge 5 L=6.4m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=False)  # edge 6 L=2.8m floor0
panels(b,6,1,3.85,5.40,w=0.95,arch=False)  # edge 6 L=2.8m floor1
panels(b,7,2,0.85,2.40,w=0.95,arch=False)  # edge 7 L=6.4m floor0
panels(b,7,2,3.85,5.40,w=0.95,arch=False)  # edge 7 L=6.4m floor1
panels(b,8,3,0.85,2.40,w=0.95,arch=False)  # edge 8 L=10.0m floor0
panels(b,8,3,3.85,5.40,w=0.95,arch=False)  # edge 8 L=10.0m floor1
bay(b,FRONT,t=0.72,w=3.2,depth=1.1,h0=0.3,h1=3.10); bay(b,FRONT,t=0.72,w=3.2,depth=1.1,h0=3.60,h1=6.4)  # reviewer: bay glass slab split per story; porch_cols(b,FRONT,width_frac=0.42,h=3.0,depth=1.9,ncols=4,t_off=-0.18)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,6.35,6.75,'trim',0.16); chimney_at(b,b.cx,b.cy+2,9.2)
# Independent reviewer fix (tranche29, separate agent): 2-story projecting bay glass slab split per story with paneled frieze bands (Sec7)
band2(b,3.15,3.5,'trim',0.15); band2(b,6.3,6.6,'trim',0.15)
finish(b,EAVE,TOTAL,['Italian Villa 2st cruciform farmhouse, 2st projecting front bay, veranda dentil entablature, polygonal east bay, bracketed cornices; photo north front','Queue footprint 211m2 height 6.240997791290283 floors None score 34.6 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
