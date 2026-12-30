#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98000625 Welch, Mathias, House, Central Point -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1st vernacular Italianate brick L-plan ~30x40ft, symmetrical side-gabled north front double-pitched shingle roof boxed cornice centred cross gable, 3 bays tall narrow windows blind round arches, 3-bay hip front porch, ell lean-to porches, frame east attachment; photos north front, ell, brick window detail
# Footprint-rooted on Overture GERS 33661161-32d2-4601-af3e-5724494b10ca (queue area 135 m2, height 6.324465751647949, floors None, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'33661161-32d2-4601-af3e-5724494b10ca','version':2,
  'outline':[[-122.91761,42.3763941],[-122.9175106,42.3762827],[-122.9174336,42.3763204],[-122.9175027,42.3763979],[-122.9174532,42.3764222],[-122.9174835,42.3764561],[-122.91761,42.3763941]]},
]
footprints.use(FOOTPRINTS, name='Welch, Mathias, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='98000625'; AZ=0; EAVE=3.8; TOTAL=6.4; FLOORS=1
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.38, 0.34, 0.3),trim=(0.9, 0.87, 0.8),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)  # side gable, ridge parallel to principal facade
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.85,arch=True,storefront=False,win_h=1.9,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=1.15)  # centred cross gable
porch_front(b,FRONT,0.92,2.9,3.1,5)  # three-bay hip-roofed front porch
chimneys(b,1,TOTAL+0.8)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: front porch too shallow; deepened porch, raised chimney
band(b,3.45,3.8,'trim',0.16)  # independent review: boxed cornice/frieze
finish(b,EAVE,TOTAL,evidence='1st vernacular Italianate brick L-plan ~30x40ft, symmetrical side-gabled north front double-pitched shingle roof boxed cornice centred cross gable, 3 bays tall narrow windows blind round arches, 3-bay hip front porch, ell lean-to porches, frame east attachment; photos north front, ell, brick window detail',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.324465751647949')

# independent review (separate agent, did not sculpt tranche 16): centred cross gable and boxed cornice under-read over the three-bay hip-roofed porch; deepened the cross-gable pediment and added the boxed-cornice band.
