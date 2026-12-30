#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 77001109 Barber Block, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 3st Barber Block 50x100ft masonry/stucco, truncated metal hip roof, west Grand Ave facade 3 bays stucco pilasters cornices paneled frieze, projecting bays, central round-arch entry, cast-iron storefronts, upper sash+transoms, roofline console/chimney ornaments; photos west front + west/south
# Footprint-rooted on Overture GERS 96dc4d8f-69b4-4686-824c-809ff5798e1e (queue area 483 m2, height 18.6, floors None, score 77.7); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'96dc4d8f-69b4-4686-824c-809ff5798e1e','version':1,
  'outline':[[-122.660592,45.5188785],[-122.660592,45.5187362],[-122.6602007,45.5187362],[-122.6602007,45.5188785],[-122.6602237,45.5188785],[-122.660592,45.5188785]]},
]
footprints.use(FOOTPRINTS, name='Barber Block')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='77001109'; AZ=270; EAVE=12.4; TOTAL=14.6; FLOORS=3
b=B(REF,wall=(0.72, 0.62, 0.52),roof=(0.4, 0.37, 0.34),trim=(0.86, 0.79, 0.68),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=0.95,arch=True,storefront=True,win_h=1.9,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
bay_front(b,FRONT,3,EAVE,side=0.18,size=4.6)  # projecting west bay
bay_front(b,FRONT,3,EAVE,side=0.82,size=4.6)  # projecting west bay
crests(b,FRONT,EAVE,count=9)  # roofline console/chimney ornaments + central crest
band(b,4.1,4.45,'trim',0.16)  # floor cornice
band(b,8.2,8.55,'trim',0.16)  # floor cornice
band(b,11.9,12.4,'trim',0.22)  # deep roof cornice/frieze
# render1 fix: render1 vs photo: projecting bays/roofline ornaments too small on west facade; enlarged bays, more crests
pediment_front(b,FRONT,EAVE,TOTAL+0.6,width_frac=0.5,depth=0.8)  # independent review: central west gablet/crest
finish(b,EAVE,TOTAL,evidence='3st Barber Block 50x100ft masonry/stucco, truncated metal hip roof, west Grand Ave facade 3 bays stucco pilasters cornices paneled frieze, projecting bays, central round-arch entry, cast-iron storefronts, upper sash+transoms, roofline console/chimney ornaments; photos west front + west/south',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=305,height_note='eave/total from nomination stories/form + photo, checked vs queue height 18.6')

# independent review (separate agent, did not sculpt tranche 16): ornate west facade gablets/cresting and projecting bays under-read against the truncated hip; added the central west pediment-gablet, enlarged both projecting bays and densified roofline crests.
