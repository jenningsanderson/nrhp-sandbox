#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000435 Nerdrum, Hjalte, House, Coos Bay -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Colonial Revival stucco composition hip roof deep overhangs, 2 east hip dormers + west shed dormer, central east entrance porch balustrade quartet Tuscan columns, 6/2 double-hung larger main windows, stucco basement; photos east front, porch, north/south, dormers
# Footprint-rooted on Overture GERS 2711258e-7a9a-48c2-b2a7-3e586b6b8595 (queue area 283 m2, height 6.101978302001953, floors None, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'2711258e-7a9a-48c2-b2a7-3e586b6b8595','version':2,
  'outline':[[-124.2178218,43.3589305],[-124.2180029,43.3589326],[-124.2180067,43.3587589],[-124.2178256,43.3587568],[-124.2178218,43.3589305]]},
]
footprints.use(FOOTPRINTS, name='Nerdrum, Hjalte, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='93000435'; AZ=90; EAVE=7.0; TOTAL=9.8; FLOORS=2
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.38, 0.35, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
columns_front(b,FRONT,4,3.9,depth=3.0,width_frac=0.5,r=0.4)  # quartet Tuscan entrance columns
balconies_front(b,FRONT,2,EAVE,count=1)  # balustrade over entrance porch
dormers_front(b,FRONT,2,EAVE,TOTAL)  # two east hip dormers
band(b,6.65,7.0,'trim',0.2)  # deep eave/cornice
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: Tuscan portico slab-like, chimney buried; deepened columns, raised chimney
porch_front(b,FRONT,0.55,3.0,3.9,4)  # independent review: entrance porch deck/balustrade over Tuscan columns
finish(b,EAVE,TOTAL,evidence='2.5st Colonial Revival stucco composition hip roof deep overhangs, 2 east hip dormers + west shed dormer, central east entrance porch balustrade quartet Tuscan columns, 6/2 double-hung larger main windows, stucco basement; photos east front, porch, north/south, dormers',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.101978302001953')

# independent review (separate agent, did not sculpt tranche 16): central entrance porch with balustrade over the quartet of Tuscan columns was missing (columns + slab only); added the porch deck/balustrade tier at the column line.
