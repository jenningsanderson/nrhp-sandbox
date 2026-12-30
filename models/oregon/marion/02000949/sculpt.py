#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 02000949 Brown, Charles and Martha, House, Stayton -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st wood Queen Anne/Foursquare, wrap porch turned posts around corner bay, intersecting hips, ornamental gabled dormers patterned shingles, drop siding; photo front/corner.
# Footprint-rooted on Overture GERS f95e6994-d980-4163-b568-f8db4d3bb687 (queue area 187 m2, height 6.232443809509277, floors None, score 78.7).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'f95e6994-d980-4163-b568-f8db4d3bb687','version':2,
  'outline':[[-122.7948121,44.7981952],[-122.7948133,44.7981216],[-122.7947679,44.7981212],[-122.7947685,44.7980822],[-122.7946303,44.798081],[-122.7946095,44.798103],[-122.7946131,44.7981156],[-122.7946129,44.7981265],[-122.7945948,44.7981263],[-122.7945943,44.7981557],[-122.7946109,44.7981558],[-122.7946103,44.7981882],[-122.7946915,44.798189],[-122.7946913,44.7982001],[-122.7947699,44.7982008],[-122.79477,44.7981949],[-122.7948121,44.7981952]]},
]
footprints.use(FOOTPRINTS, name='Brown, Charles and Martha, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='02000949'; AZ=90; EAVE=6.6; TOTAL=9.6; FLOORS=2
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.4, 0.35, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.0,arch=False,storefront=False,win_h=1.6)
porch_front(b,FRONT,1.6,2.6,3.3,7)
bay_front(b,FRONT,2,EAVE,0.8,2.8)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: wrap porch widened/deepened around corner bay per photo
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; porch_front(b,FRONT,0.95 -> porch_front(b,FRONT,1.6
finish(b,EAVE,TOTAL,evidence='2st wood Queen Anne/Foursquare, wrap porch turned posts around corner bay, intersecting hips, ornamental gabled dormers patterned shingles, drop siding; photo front/corner',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.232443809509277')
