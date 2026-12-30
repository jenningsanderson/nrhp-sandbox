#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000513 Women's Civic Improvement Clubhouse, Ashland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1st frame Craftsman clubhouse 74.5x61.5ft incl 29.8x14ft east porch, wood-shingle walls, hipped shingle roof N-S ridge + 3 intersecting front gables, east gable dormer 3 windows, grouped casements, 4 Doric porch columns; photos east front + north side
# Footprint-rooted on Overture GERS b537fb82-edd6-4492-a5b8-3d3d3f5cd18a (queue area 462 m2, height 5.108864784240723, floors 2, score 78.0); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'b537fb82-edd6-4492-a5b8-3d3d3f5cd18a','version':3,
  'outline':[[-122.7165869,42.19599],[-122.7168759,42.1960355],[-122.7168969,42.1959579],[-122.7168522,42.1959517],[-122.7168871,42.1958483],[-122.7166246,42.1958028],[-122.7166078,42.1958628],[-122.7166357,42.1958679],[-122.7166162,42.1959362],[-122.7166008,42.1959342],[-122.7165869,42.19599]]},
]
footprints.use(FOOTPRINTS, name="Women's Civic Improvement Clubhouse")
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='89000513'; AZ=90; EAVE=3.8; TOTAL=6.4; FLOORS=1
b=B(REF,wall=(0.62, 0.55, 0.45),roof=(0.38, 0.33, 0.28),trim=(0.88, 0.84, 0.74),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)  # hipped roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.6,arch=False,storefront=False,win_h=1.4,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,EAVE+2.1,width_frac=0.95,depth=1.0)  # central intersecting front gable
porch_front(b,FRONT,0.98,4.3,3.2,4)  # covered east entrance porch, 4 Doric columns in text/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # east attic gable dormer
chimneys(b,1,TOTAL+0.8)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: front gable/porch read too weak on east face; enlarged pediment gable + porch depth, raised chimney
band(b,0,0.55,'stone',0.1)  # independent review: stucco/stone foundation skirt
finish(b,EAVE,TOTAL,evidence='1st frame Craftsman clubhouse 74.5x61.5ft incl 29.8x14ft east porch, wood-shingle walls, hipped shingle roof N-S ridge + 3 intersecting front gables, east gable dormer 3 windows, grouped casements, 4 Doric porch columns; photos east front + north side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.108864784240723')

# independent review (separate agent, did not sculpt tranche 16): east porch was shallower than the stated 29ft10in x 14ft covered porch and grouped casements read as single windows; deepened the porch to 4.3m and widened the openings, with a stone foundation band.
