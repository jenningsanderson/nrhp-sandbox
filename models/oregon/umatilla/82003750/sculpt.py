#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003750 Hendricks Building (K.O.T.M.), Pendleton -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st High Victorian Italianate brick 32.5x100ft long axis E-W east shopfronts Main St, segmental-arch 2nd windows architrave/belt, strip pilasters double bays, corbeled cornice parapet recessed panels 7 flues, cast-iron storefront columns corner entry, built-up flat roof, light brown paint off-white trim; photos east front, south side, detail
# Footprint-rooted on Overture GERS 540f2a55-dac5-443a-bb02-e6072b532b0a (queue area 277 m2, height None, floors None, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'540f2a55-dac5-443a-bb02-e6072b532b0a','version':1,
  'outline':[[-118.7864394,45.6706572],[-118.7864886,45.670736],[-118.7868288,45.6706324],[-118.7867799,45.6705537],[-118.7864394,45.6706572]]},
]
footprints.use(FOOTPRINTS, name='Hendricks Building (K.O.T.M.)')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='82003750'; AZ=90; EAVE=7.6; TOTAL=8.4; FLOORS=2
b=B(REF,wall=(0.66, 0.52, 0.42),roof=(0.42, 0.4, 0.38),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
flat_roof2(b,EAVE)  # flat/parapet roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=2.8,w=0.95,arch=True,storefront=True,win_h=2.0,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
band(b,3.8,4.1,'trim',0.16)  # belt course
band(b,7.15,7.6,'trim',0.22)  # corbeled cornice/parapet
crests(b,FRONT,EAVE,count=7)  # parapet panel/flue ornaments
awning_front(b,FRONT,3.5,0.97,1.6)  # storefront awning line
# render1 fix: render1 vs photo: storefront awning/parapet ornaments under-read; deeper awning, more crests
finish(b,EAVE,TOTAL,evidence='2st High Victorian Italianate brick 32.5x100ft long axis E-W east shopfronts Main St, segmental-arch 2nd windows architrave/belt, strip pilasters double bays, corbeled cornice parapet recessed panels 7 flues, cast-iron storefront columns corner entry, built-up flat roof, light brown paint off-white trim; photos east front, south side, detail',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')

# independent review (separate agent, did not sculpt tranche 16): Section 7 counts seven intact corbeled flues on the parapet; render2 had six crests and an oversize awning. Set seven flue crests and reduced the awning.
