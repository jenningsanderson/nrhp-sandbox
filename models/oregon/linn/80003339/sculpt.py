#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003339 Chamberlain, George Earle, House, Albany -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Eastlake 2.5st 56x37ft nearly 60ft high, hip+gable roofs, 2st slant front bay eagle pediment, wall dormer, wrap porch turned posts, side bays; photo front bay/porch
# Footprint-rooted on Overture GERS 736174df-c41f-42a8-b85d-5fc57dbeb273 (queue area 211 m2, height 7.034536361694336, floors None, score 34.3). Front edge 4 (7.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'736174df-c41f-42a8-b85d-5fc57dbeb273','version':2,
  'outline':[[-123.1021626,44.6326012],[-123.1021664,44.6326207],[-123.1021494,44.6326224],[-123.1021603,44.6326782],[-123.1021771,44.6326766],[-123.102191,44.6327477],[-123.1022228,44.6327446],[-123.1022199,44.6327295],[-123.1022412,44.6327274],[-123.1022429,44.6327362],[-123.1022756,44.632733],[-123.1022739,44.6327245],[-123.1023426,44.6327177],[-123.1023306,44.6326562],[-123.1023129,44.632658],[-123.1023027,44.6326057],[-123.1022665,44.6326093],[-123.102256,44.6325556],[-123.1021624,44.6325649],[-123.1021693,44.6326006],[-123.1021626,44.6326012]]},
]
footprints.use(FOOTPRINTS, name='Chamberlain, George Earle, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003339'; AZ=68; EAVE=7.2; TOTAL=12.4; FRONT=4
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.3, 0.27, 0.25),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,2,2,0.85,2.40,w=0.95,arch=False)  # edge 2 L=6.2m floor0
panels(b,2,2,4.15,5.70,w=0.95,arch=False)  # edge 2 L=6.2m floor1
panels(b,4,2,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 4 L=7.9m floor0
panels(b,4,2,4.15,5.70,w=0.95,arch=False)  # edge 4 L=7.9m floor1
panels(b,9,1,0.85,2.40,w=0.95,arch=False)  # edge 9 L=2.6m floor0
panels(b,9,1,4.15,5.70,w=0.95,arch=False)  # edge 9 L=2.6m floor1
panels(b,11,2,0.85,2.40,w=0.95,arch=False)  # edge 11 L=5.5m floor0
panels(b,11,2,4.15,5.70,w=0.95,arch=False)  # edge 11 L=5.5m floor1
panels(b,12,2,0.85,2.40,w=0.95,arch=False)  # edge 12 L=6.9m floor0
panels(b,12,2,4.15,5.70,w=0.95,arch=False)  # edge 12 L=6.9m floor1
panels(b,14,2,0.85,2.40,w=0.95,arch=False)  # edge 14 L=5.8m floor0
panels(b,14,2,4.15,5.70,w=0.95,arch=False)  # edge 14 L=5.8m floor1
panels(b,15,1,0.85,2.40,w=0.95,arch=False)  # edge 15 L=2.9m floor0
panels(b,15,1,4.15,5.70,w=0.95,arch=False)  # edge 15 L=2.9m floor1
panels(b,16,2,0.85,2.40,w=0.95,arch=False)  # edge 16 L=6.0m floor0
panels(b,16,2,4.15,5.70,w=0.95,arch=False)  # edge 16 L=6.0m floor1
panels(b,17,2,0.85,2.40,w=0.95,arch=False)  # edge 17 L=7.5m floor0
panels(b,17,2,4.15,5.70,w=0.95,arch=False)  # edge 17 L=7.5m floor1
panels(b,18,1,0.85,2.40,w=0.95,arch=False)  # edge 18 L=4.0m floor0
panels(b,18,1,4.15,5.70,w=0.95,arch=False)  # edge 18 L=4.0m floor1
bay(b,FRONT,t=0.42,w=3.6,depth=1.1,h0=0.3,h1=3.40); bay(b,FRONT,t=0.42,w=3.6,depth=1.1,h0=3.90,h1=7.0)  # reviewer: bay glass slab split per story; porch_cols(b,FRONT,width_frac=0.45,h=3.0,depth=1.9,ncols=4,t_off=0.2)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
gablet(b,FRONT,t=0.42,w=2.8,h0=7.0,h=11.2); chimney_at(b,b.cx+3,b.cy,13.0)
# Independent reviewer fix (tranche29, separate agent): 2-story slant bay glass slab split into paneled stories (Sec7 cornice/pediment), wall dormer reduced
band2(b,3.5,3.85,'trim',0.16)
finish(b,EAVE,TOTAL,['Eastlake 2.5st 56x37ft nearly 60ft high, hip+gable roofs, 2st slant front bay eagle pediment, wall dormer, wrap porch turned posts, side bays; photo front bay/porch','Queue footprint 211m2 height 7.034536361694336 floors None score 34.3 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
