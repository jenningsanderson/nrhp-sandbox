#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002965 O'Kane Building, Bend -- MANUAL bespoke, tranche 15.
# Evidence read/viewed: 2st O Kane reinforced concrete 140x100ft, Oregon/Bond facades storefronts+offices, flat roof raised L section, parapet cornice; historic photo corner.
# Footprint-rooted on Overture GERS 2e4f801e-6f56-4c8c-8427-fbb390c7b657 (queue area 1210 m2, height None, floors None, score 78.2).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'2e4f801e-6f56-4c8c-8427-fbb390c7b657','version':1,
  'outline':[[-121.3124693,44.059012],[-121.3128857,44.0592443],[-121.3131057,44.0590405],[-121.3130004,44.0589818],[-121.3126893,44.0588083],[-121.3124693,44.059012]]},
]
footprints.use(FOOTPRINTS, name="O'Kane Building")
from _t10_helpers import *
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF='86002965'; AZ=0; EAVE=8.6; TOTAL=9.5; FLOORS=2
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.87, 0.8),accent=(0.38, 0.35, 0.32))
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
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.3,w=1.5,arch=False,storefront=True,win_h=1.9)
awning_front(b,FRONT,4.2,0.96,2.2)
band(b,4.6,5.0,'trim',0.15)
crests(b,FRONT,EAVE,7)
# independent review fix: flat-roof parapet cornice band + wider storefront awning per corner photo (140x100ft)
band(b,EAVE-0.55,EAVE-0.05,'trim',0.22)
# render1 fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer
finish(b,EAVE,TOTAL,evidence='2st O Kane reinforced concrete 140x100ft, Oregon/Bond facades storefronts+offices, flat roof raised L section, parapet cornice; historic photo corner',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=(215-AZ)%360,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')
