#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000774 Whiteside, Charles and Ibby, House, Corvallis -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st airplane Craftsman bungalow, east 3 stacked gables, low crossing gables pagoda eaves, wrap porch river-rock columns/chimney, taupe cedar lap; SUBSTITUTE Commons photo (Photos PDF map only) viewed.
# Footprint-rooted on Overture GERS ff1b5d72-b130-4e37-b588-c6dfae0a74a7 (queue area 214 m2, height 5.567148208618164, floors None, score 78.5).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ff1b5d72-b130-4e37-b588-c6dfae0a74a7','version':2,
  'outline':[[-123.2669131,44.5628152],[-123.2669875,44.5628338],[-123.2670428,44.5627213],[-123.2669665,44.5627023],[-123.2669595,44.5627164],[-123.2669503,44.562714],[-123.2669563,44.5627017],[-123.266871,44.5626805],[-123.2668645,44.5626938],[-123.2668512,44.5626905],[-123.2668399,44.5627134],[-123.2668093,44.5627058],[-123.2667759,44.5627738],[-123.2669163,44.5628088],[-123.2669131,44.5628152]]},
]
footprints.use(FOOTPRINTS, name='Whiteside, Charles and Ibby, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='07000774'; AZ=90; EAVE=3.6; TOTAL=5.7; FLOORS=1
b=B(REF,wall=(0.72, 0.64, 0.52),roof=(0.4, 0.37, 0.33),trim=(0.93, 0.9, 0.84),accent=(0.45, 0.4, 0.34))
FRONT=front_edge(b,AZ)
# longest edge facing within 60deg of AZ (segmented facade fix)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]
b.walls(EAVE)
band(b,0,0.45,'stone',0.1)
b.gable_roof(EAVE,TOTAL,axis=NORM)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.15,arch=False,storefront=False,win_h=1.45)
porch_front(b,FRONT,0.98,2.7,3.0,6)
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.72,1.0)
chimneys(b,1,TOTAL)
# independent review fix: stacked-gable pediment widened + wrap porch deepened per substitute Commons photo
band(b,0,0.8,'stone',0.15)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; TOTAL=6.8 -> TOTAL=5.7
finish(b,EAVE,TOTAL,evidence='1.5st airplane Craftsman bungalow, east 3 stacked gables, low crossing gables pagoda eaves, wrap porch river-rock columns/chimney, taupe cedar lap; SUBSTITUTE Commons photo (Photos PDF map only) viewed',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch='substitute-photo',materials=[{'kind': 'nominationText', 'cache': 'conflation/oregon/cache/07000774-Text.pdf'}, {'kind': 'substitutePhoto', 'label': 'SUBSTITUTE Wikimedia Commons 2009 photo; nomination Photos PDF map only', 'cache': 'conflation/oregon/cache/07000774-substitute-commons.jpg', 'url': 'https://en.wikipedia.org/wiki/Charles_and_Ibby_Whiteside_House'}],az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.567148208618164')
