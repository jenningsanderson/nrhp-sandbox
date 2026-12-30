#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88000092 Cooper, James S. and Jennie M., House, Independence -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Gothic Revival 1.5st wood weatherboard T-plan, tall sharp gable central facade gable, wood shingle diamond band finials, porches; photo steep central gable lancet
# Footprint-rooted on Overture GERS fd83ceb7-4c92-49e8-8112-b56645df890d (queue area 1778 m2, height 5.5317158699035645, floors None, score 34.1). Front edge 7 (24.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fd83ceb7-4c92-49e8-8112-b56645df890d','version':2,
  'outline':[[-123.1869651,44.8499846],[-123.1872451,44.8499846],[-123.1872461,44.8499564],[-123.1872811,44.8499554],[-123.1872811,44.8498617],[-123.1873201,44.8498596],[-123.1873201,44.8497669],[-123.1873551,44.8497669],[-123.1873561,44.8495419],[-123.1873211,44.8495409],[-123.1873201,44.8494388],[-123.1871231,44.8494409],[-123.1871181,44.8494586],[-123.1870361,44.8494586],[-123.1870351,44.8494742],[-123.1870041,44.8494752],[-123.1869981,44.8495523],[-123.1869631,44.8495523],[-123.1869631,44.8496502],[-123.1869361,44.8496502],[-123.1869391,44.8498252],[-123.1868911,44.8498252],[-123.1868911,44.8498981],[-123.1869101,44.8498992],[-123.1869111,44.8499606],[-123.1869651,44.8499617],[-123.1869651,44.8499846]]},
]
footprints.use(FOOTPRINTS, name='Cooper, James S. and Jennie M., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88000092'; AZ=-120; EAVE=4.4; TOTAL=9.2; FRONT=7
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.38, 0.34, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,6,0.85,2.40,w=1.15,arch=True)  # edge 0 L=22.1m floor0
panels(b,1,1,0.85,2.40,w=0.95,arch=True)  # edge 1 L=3.1m floor0
panels(b,2,1,0.85,2.40,w=0.95,arch=True)  # edge 2 L=2.8m floor0
panels(b,3,3,0.85,2.40,w=0.95,arch=True)  # edge 3 L=10.4m floor0
panels(b,4,1,0.85,2.40,w=0.95,arch=True)  # edge 4 L=3.1m floor0
panels(b,5,3,0.85,2.40,w=0.95,arch=True)  # edge 5 L=10.2m floor0
panels(b,6,1,0.85,2.40,w=0.95,arch=True)  # edge 6 L=2.8m floor0
panels(b,7,7,0.85,2.40,w=1.15,arch=True,door_at=3)  # edge 7 L=24.9m floor0
panels(b,8,1,0.85,2.40,w=0.95,arch=True)  # edge 8 L=2.8m floor0
panels(b,9,3,0.85,2.40,w=0.95,arch=True)  # edge 9 L=11.3m floor0
panels(b,10,5,0.85,2.40,w=0.95,arch=True)  # edge 10 L=15.5m floor0
panels(b,12,2,0.85,2.40,w=0.95,arch=True)  # edge 12 L=6.5m floor0
panels(b,15,3,0.85,2.40,w=0.95,arch=True)  # edge 15 L=8.5m floor0
panels(b,16,1,0.85,2.40,w=0.95,arch=True)  # edge 16 L=2.8m floor0
panels(b,17,3,0.85,2.40,w=0.95,arch=True)  # edge 17 L=10.8m floor0
panels(b,19,6,0.85,2.40,w=1.15,arch=True)  # edge 19 L=19.3m floor0
panels(b,20,1,0.85,2.40,w=0.95,arch=True)  # edge 20 L=3.8m floor0
panels(b,21,2,0.85,2.40,w=0.95,arch=True)  # edge 21 L=8.1m floor0
panels(b,23,2,0.85,2.40,w=0.95,arch=True)  # edge 23 L=6.8m floor0
panels(b,24,1,0.85,2.40,w=0.95,arch=True)  # edge 24 L=4.3m floor0
gablet(b,FRONT,t=0.5,w=3.4,h0=3.6,h=9.4); porch_cols(b,FRONT,width_frac=0.5,h=2.7,depth=1.8,ncols=4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx+5,b.cy,9.8); band2(b,3.9,4.3,'accent',0.14)
# Independent reviewer fix (tranche29, separate agent): held confirmed; azimuth to west Gothic front 3/4
finish(b,EAVE,TOTAL,['Gothic Revival 1.5st wood weatherboard T-plan, tall sharp gable central facade gable, wood shingle diamond band finials, porches; photo steep central gable lancet','Queue footprint 1778m2 height 5.5317158699035645 floors None score 34.1 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs rematch'],materials=None,held=True,held_reason='Footprint 1778m2 bbox37x60m merged complex vs 1.5st Gothic house; clearly merged, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
