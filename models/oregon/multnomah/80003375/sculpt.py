#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003375 Sprague-Marshall-Bowie House, Portland -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: Italianate slant-bay front, paired entry doors covered porch wrap east, square posts brackets flat porch roof, bracketed cornice; photo front/side.
# Footprint-rooted on Overture GERS 86ca1ea4-8c70-4299-a1d5-663954147bbc (queue area 164 m2, height 6.1, floors 2, score 78.1).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'86ca1ea4-8c70-4299-a1d5-663954147bbc','version':1,
  'outline':[[-122.6973849,45.5280944],[-122.6972672,45.5280958],[-122.6972687,45.5281593],[-122.697255,45.528168],[-122.6972567,45.5281878],[-122.6972724,45.5281955],[-122.6972729,45.5282076],[-122.6973004,45.5282071],[-122.6973016,45.5282387],[-122.6973326,45.5282381],[-122.6973329,45.5282453],[-122.6974062,45.5282439],[-122.6974039,45.5281807],[-122.6974118,45.5281734],[-122.6974111,45.5281546],[-122.6973998,45.5281483],[-122.697399,45.5281132],[-122.6973854,45.5281133],[-122.6973849,45.5280944]]},
]
footprints.use(FOOTPRINTS, name='Sprague-Marshall-Bowie House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='80003375'; AZ=0; EAVE=7.2; TOTAL=9.0; FLOORS=2
b=B(REF,wall=(0.74, 0.68, 0.6),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.89, 0.82),accent=(0.42, 0.36, 0.3))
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
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.7)
bay_front(b,FRONT,2,EAVE,0.65,3.7)
porch_front(b,FRONT,0.85,2.4,3.4,5)
band(b,EAVE-0.55,EAVE-0.1,'trim',0.16)
chimneys(b,1,TOTAL)
# independent review fix: slant bay enlarged + covered porch widened per front photo
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='Italianate slant-bay front, paired entry doors covered porch wrap east, square posts brackets flat porch roof, bracketed cornice; photo front/side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.1')
