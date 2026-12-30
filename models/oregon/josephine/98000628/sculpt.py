#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98000628 Clark-McConnell House, Grants Pass -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 1.5st wood raked-shingle core+wing steep double-pitch roof 36x36ft, notched arched portico stucco half-timber, south picture windows, stepped brick chimney; historic photo.
# Footprint-rooted on Overture GERS 6ad16cdb-f762-471f-8ad3-db85d0842297 (queue area 146 m2, height 6.806836128234863, floors None, score 78.1).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'6ad16cdb-f762-471f-8ad3-db85d0842297','version':2,
  'outline':[[-123.3285333,42.431091],[-123.3285453,42.4310632],[-123.3286329,42.4310839],[-123.3286737,42.4309895],[-123.3285349,42.4309568],[-123.3284821,42.431079],[-123.3285333,42.431091]]},
]
footprints.use(FOOTPRINTS, name='Clark-McConnell House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='98000628'; AZ=180; EAVE=4.6; TOTAL=8.6; FLOORS=1
b=B(REF,wall=(0.62, 0.54, 0.44),roof=(0.36, 0.32, 0.28),trim=(0.9, 0.86, 0.78),accent=(0.45, 0.36, 0.28))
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
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.1,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.4,1.8,2.9,3)
chimneys(b,1,TOTAL)
# independent review fix: steep double-pitch gable pediment + stone base per historic photo
pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.6,0.9)
band(b,0,0.9,'stone',0.14)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; w=1.3 -> w=1.1
finish(b,EAVE,TOTAL,evidence='1.5st wood raked-shingle core+wing steep double-pitch roof 36x36ft, notched arched portico stucco half-timber, south picture windows, stepped brick chimney; historic photo',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.806836128234863')
