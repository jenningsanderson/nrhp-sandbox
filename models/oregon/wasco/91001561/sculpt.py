#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001561 Sharp, Edward F., Residential Ensemble, The Dalles -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: Sharp ensemble 3 houses (Queen Anne cottage/Craftsman bungalow/Foursquare); matched footprint is one house, modelled Foursquare form hip+dormer+porch from photos.
# Footprint-rooted on Overture GERS cd37c19a-2305-4be1-86fc-65bd9db21d06 (queue area 127 m2, height 5.458380222320557, floors None, score 78.7).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'cd37c19a-2305-4be1-86fc-65bd9db21d06','version':2,
  'outline':[[-121.1818742,45.5990891],[-121.1820373,45.5991628],[-121.1820956,45.5990996],[-121.1819325,45.5990259],[-121.1818742,45.5990891]]},
]
footprints.use(FOOTPRINTS, name='Sharp, Edward F., Residential Ensemble')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='91001561'; AZ=35; EAVE=6.4; TOTAL=9.0; FLOORS=2
b=B(REF,wall=(0.76, 0.7, 0.6),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.89, 0.83),accent=(0.38, 0.32, 0.27))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.1,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,0.85,2.0,3.2,5)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# independent review fix: held confirmed (3-house ensemble, footprint identity unestablished); front gable pediment added to held model
pediment_front(b,FRONT,EAVE,TOTAL-0.5,0.5,0.7)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='Sharp ensemble 3 houses (Queen Anne cottage/Craftsman bungalow/Foursquare); matched footprint is one house, modelled Foursquare form hip+dormer+porch from photos',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=True,held_reason='HELD ensemble of 3 houses; single matched footprint identity among 400/404 E Fourth + 504 Federal not established, needs rematch/identification',mismatch='ensemble-single-footprint-unidentified',materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.458380222320557')
