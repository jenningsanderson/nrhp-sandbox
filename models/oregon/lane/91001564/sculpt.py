#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001564 Alpha Phi Sorority House, Eugene -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Norman farmhouse L-plan daylight basement, stucco 1st/gable ends wood bevel siding upper flared overhang, steep main gable N-S intersecting gables, east projecting entry gable + larger south gable, multipane casements, 2 interior chimneys, 1957 south addition; photos east front, north, west, south steep gables
# Footprint-rooted on Overture GERS c9d07887-e743-4804-a032-1187e3683a02 (queue area 686 m2, height 7.420253276824951, floors None, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'c9d07887-e743-4804-a032-1187e3683a02','version':2,
  'outline':[[-123.0823169,44.0483142],[-123.0825477,44.0483126],[-123.0825456,44.0481527],[-123.0824678,44.0481533],[-123.0824661,44.0480254],[-123.0824894,44.0480252],[-123.0824882,44.0479308],[-123.0823031,44.047932],[-123.0823063,44.048175],[-123.0822898,44.0481751],[-123.0822907,44.0482461],[-123.082316,44.048246],[-123.0823169,44.0483142]]},
]
footprints.use(FOOTPRINTS, name='Alpha Phi Sorority House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='91001564'; AZ=90; EAVE=7.4; TOTAL=12.2; FLOORS=2
b=B(REF,wall=(0.55, 0.48, 0.42),roof=(0.32, 0.3, 0.28),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL)  # gable along footprint principal axis
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
band(b,0,2.6,'stone',0.06)  # stucco first storey
pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.5,depth=1.9)  # projecting east entry gable
bay_front(b,FRONT,3,EAVE,side=0.3,size=3.4)  # oriel/bay window east front
dormers_front(b,FRONT,1,EAVE,TOTAL)  # intersecting gable dormers
porch_front(b,FRONT,0.36,1.9,3.2,2)  # arched entry recess cue
chimneys(b,2,TOTAL+1.0)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: east entry gable under-read, chimneys buried; enlarged entry gable, raised chimneys
finish(b,EAVE,TOTAL,evidence='2.5st Norman farmhouse L-plan daylight basement, stucco 1st/gable ends wood bevel siding upper flared overhang, steep main gable N-S intersecting gables, east projecting entry gable + larger south gable, multipane casements, 2 interior chimneys, 1957 south addition; photos east front, north, west, south steep gables',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 7.420253276824951')

# independent review (separate agent, did not sculpt tranche 16): openings modelled three full floors over the whole L (incl. 1957 wing), giving a four-row dormitory bar; Section 7 is 2.5 storeys over a daylight basement. Set two opening floors, reduced the stucco band to the first storey and deepened the projecting east entry gable.
