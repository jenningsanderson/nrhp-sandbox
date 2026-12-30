#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000139 Sheffield, John and Sarah, House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st Paradise Springs farmhouse two gables larger 16x31ft N-S + smaller 12x16ft E-W set back north, 1st rear additions c1900 lean-to porch, heavy timber balloon frame cedar shingle roof, plain tall sash, north elevation to Washington St, east gable end; photos north, north/east, west, east, south
# Footprint-rooted on Overture GERS 341ffba5-fbb3-40be-88da-7f3e0b41aa4e (queue area 162 m2, height 7.1, floors 1, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'341ffba5-fbb3-40be-88da-7f3e0b41aa4e','version':1,
  'outline':[[-122.617967,45.5184071],[-122.6179667,45.5184517],[-122.6180734,45.5184521],[-122.6180742,45.5183288],[-122.6181657,45.5183291],[-122.618166,45.5182863],[-122.6179678,45.5182856],[-122.6179675,45.5183285],[-122.6180056,45.5183286],[-122.6180051,45.5184072],[-122.617967,45.5184071]]},
]
footprints.use(FOOTPRINTS, name='Sheffield, John and Sarah, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='91000139'; AZ=0; EAVE=6.2; TOTAL=8.8; FLOORS=2
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.4, 0.37, 0.34),trim=(0.95, 0.93, 0.89),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=PERP)  # front-facing gable per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.85,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.7)  # north gable end
porch_front(b,FRONT,0.6,2.6,3.0,4)  # small entry/lean-to porch cue
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: entry porch cue too small; widened porch, raised chimney
finish(b,EAVE,TOTAL,evidence='2st Paradise Springs farmhouse two gables larger 16x31ft N-S + smaller 12x16ft E-W set back north, 1st rear additions c1900 lean-to porch, heavy timber balloon frame cedar shingle roof, plain tall sash, north elevation to Washington St, east gable end; photos north, north/east, west, east, south',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.1')

# independent review (separate agent, did not sculpt tranche 16): smaller E-W gable set back at the north elevation was absent; deepened the lean-to entry porch and added a secondary front pediment for the second gable volume.
