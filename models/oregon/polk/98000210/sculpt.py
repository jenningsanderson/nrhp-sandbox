#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98000210 Craven, Joseph and Priscilla, House, Monmouth -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Vernacular Gothic 1.5st cross-gabled balloon frame 33x44ft, steep roof central brick chimney, weatherboard 4/4 elongated sash; photo cross gables
# Footprint-rooted on Overture GERS ec992995-a98a-4799-aef2-a951f931f7e1 (queue area 155 m2, height 4.386232852935791, floors None, score 34.2). Front edge 1 (6.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ec992995-a98a-4799-aef2-a951f931f7e1','version':2,
  'outline':[[-123.2260746,44.8487305],[-123.2260157,44.8487313],[-123.2260174,44.8487921],[-123.2260673,44.8487914],[-123.226068,44.8488161],[-123.2261119,44.8488155],[-123.226113,44.8488535],[-123.226172,44.8488527],[-123.2261703,44.8487946],[-123.2262025,44.8487942],[-123.2262009,44.8487363],[-123.2261472,44.8487371],[-123.2261463,44.8487028],[-123.2260739,44.8487039],[-123.2260746,44.8487305]]},
]
footprints.use(FOOTPRINTS, name='Craven, Joseph and Priscilla, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='98000210'; AZ=61; EAVE=4.2; TOTAL=8.6; FRONT=1
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.34, 0.31, 0.29),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=4.6m floor0
panels(b,1,2,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 1 L=6.7m floor0
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=3.9m floor0
panels(b,3,1,0.85,2.40,w=0.95,arch=False)  # edge 3 L=2.7m floor0
panels(b,4,1,0.85,2.40,w=0.95,arch=False)  # edge 4 L=3.5m floor0
panels(b,5,1,0.85,2.40,w=0.95,arch=False)  # edge 5 L=4.2m floor0
panels(b,6,1,0.85,2.40,w=0.95,arch=False)  # edge 6 L=4.7m floor0
panels(b,7,2,0.85,2.40,w=0.95,arch=False)  # edge 7 L=6.4m floor0
panels(b,9,2,0.85,2.40,w=0.95,arch=False)  # edge 9 L=6.4m floor0
panels(b,10,1,0.85,2.40,w=0.95,arch=False)  # edge 10 L=4.2m floor0
panels(b,11,1,0.85,2.40,w=0.95,arch=False)  # edge 11 L=3.8m floor0
panels(b,12,2,0.85,2.40,w=0.95,arch=False)  # edge 12 L=5.7m floor0
panels(b,13,1,0.85,2.40,w=0.95,arch=False)  # edge 13 L=2.9m floor0
gablet(b,FRONT,t=0.5,w=3.6,h0=3.8,h=8.4); chimney_at(b,b.cx,b.cy,9.2)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised porch_cols feature(s) from Section 7/photo
porch_cols(b,FRONT,width_frac=0.45,h=2.6,depth=1.7,ncols=3); # reviewer: bay slab removed
# Independent reviewer fix (tranche29, separate agent): front bay glass slab removed (cross-gabled front, no bay in photo), porch kept, azimuth 3/4
finish(b,EAVE,TOTAL,['Vernacular Gothic 1.5st cross-gabled balloon frame 33x44ft, steep roof central brick chimney, weatherboard 4/4 elongated sash; photo cross gables','Queue footprint 155m2 height 4.386232852935791 floors None score 34.2 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
