#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85001336 Graves-Fisher-Strong House, Monmouth -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Stick/Eastlake 2st+attic, variegated siding, cross gables sunbursts, porches bays, 3 chimneys semi-flared; aerial photo cross-gable roofs
# Footprint-rooted on Overture GERS c3b62fc5-55b6-4dee-acc2-982da48236b3 (queue area 197 m2, height 4.667654991149902, floors None, score 34.6). Front edge 1 (15.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c3b62fc5-55b6-4dee-acc2-982da48236b3','version':2,
  'outline':[[-123.2321643,44.8492792],[-123.2319911,44.8492819],[-123.2319954,44.8494207],[-123.231997,44.8494207],[-123.2319982,44.8494579],[-123.2320984,44.8494563],[-123.2320973,44.8494191],[-123.2321134,44.8494188],[-123.2321103,44.8493219],[-123.2321656,44.849321],[-123.2321643,44.8492792]]},
]
footprints.use(FOOTPRINTS, name='Graves-Fisher-Strong House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='85001336'; AZ=59; EAVE=6.0; TOTAL=9.6; FRONT=1
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.3, 0.27, 0.24),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,4,0.85,2.40,w=0.95,arch=False)  # edge 0 L=13.7m floor0
panels(b,0,4,3.55,5.10,w=0.95,arch=False)  # edge 0 L=13.7m floor1
panels(b,1,5,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 1 L=15.3m floor0
panels(b,1,5,3.55,5.10,w=0.95,arch=False)  # edge 1 L=15.3m floor1
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=4.1m floor0
panels(b,2,1,3.55,5.10,w=0.95,arch=False)  # edge 2 L=4.1m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=7.9m floor0
panels(b,3,2,3.55,5.10,w=0.95,arch=False)  # edge 3 L=7.9m floor1
panels(b,4,1,0.85,2.40,w=0.95,arch=False)  # edge 4 L=4.1m floor0
panels(b,4,1,3.55,5.10,w=0.95,arch=False)  # edge 4 L=4.1m floor1
panels(b,6,3,0.85,2.40,w=0.95,arch=False)  # edge 6 L=10.7m floor0
panels(b,6,3,3.55,5.10,w=0.95,arch=False)  # edge 6 L=10.7m floor1
panels(b,7,1,0.85,2.40,w=0.95,arch=False)  # edge 7 L=4.4m floor0
panels(b,7,1,3.55,5.10,w=0.95,arch=False)  # edge 7 L=4.4m floor1
panels(b,8,1,0.85,2.40,w=0.95,arch=False)  # edge 8 L=4.6m floor0
panels(b,8,1,3.55,5.10,w=0.95,arch=False)  # edge 8 L=4.6m floor1
gablet(b,FRONT,t=0.5,w=3.0,h0=4.8,h=9.8); porch_cols(b,FRONT,width_frac=0.55,h=2.8,depth=1.8,ncols=4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx-3,b.cy-2,10.2); chimney_at(b,b.cx+3,b.cy+2,10.2); bay(b,FRONT,t=0.8,w=2.4,depth=0.9,h0=0.3,h1=2.70); bay(b,FRONT,t=0.8,w=2.4,depth=0.9,h0=3.20,h1=5.6)  # reviewer: bay glass slab split per story
# Independent reviewer fix (tranche29, separate agent): bay glass slab split per story; third chimney (Sec7 three chimneys), sunburst gable accent
chimney_at(b,b.cx,b.cy+4,10.2); band2(b,3.0,3.3,'accent',0.13)
finish(b,EAVE,TOTAL,['Stick/Eastlake 2st+attic, variegated siding, cross gables sunbursts, porches bays, 3 chimneys semi-flared; aerial photo cross-gable roofs','Queue footprint 197m2 height 4.667654991149902 floors None score 34.6 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
