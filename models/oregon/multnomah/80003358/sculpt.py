#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003358 Buckler-Henry House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st+attic red-brick Queen Anne/Eastlake, 33x44ft widest, irregular cross plan (footprint rectangle fills notches - caveat), steep mixed roof central A-roof ridge 13ft above attic floor +5 gables/hips, front slanted bay, east square bays, NW 2nd-floor balcony over entry, front porch tapered columns, 3 chimneys; photos NW/SE corners, east bay, balcony (front obscured by trees)
# Footprint-rooted on Overture GERS 1b205872-4ecd-4519-916c-a131f8934c93 (queue area 182 m2, height 11.0, floors 2, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'1b205872-4ecd-4519-916c-a131f8934c93','version':1,
  'outline':[[-122.6420152,45.5039701],[-122.642016,45.50384],[-122.6418548,45.5038395],[-122.641854,45.5039696],[-122.6420152,45.5039701]]},
]
footprints.use(FOOTPRINTS, name='Buckler-Henry House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='80003358'; AZ=0; EAVE=6.9; TOTAL=11.6; FLOORS=2
b=B(REF,wall=(0.52, 0.27, 0.2),roof=(0.3, 0.28, 0.26),trim=(0.86, 0.82, 0.74),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.7,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
bay_front(b,FRONT,2,EAVE,side=0.68,size=3.7)  # front slanted bay
porch_front(b,FRONT,0.52,2.3,3.5,4)  # front porch, tapered columns
balconies_front(b,FRONT,2,EAVE,count=1)  # NW second-floor balcony over entry
dormers_front(b,FRONT,3,EAVE,TOTAL)  # small front gables/dormers of mixed roof
band(b,0,0.7,'stone',0.12)  # stuccoed foundation/water table
chimneys(b,3,TOTAL+1.0)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: roof not steep enough, front bay/porch small; steepened total, enlarged bay+porch, raised chimneys
pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5,depth=0.9)  # independent review: steep front cross gable
bay_front(b,FRONT,2,EAVE,side=0.3,size=3.4)  # independent review: second front bay of the cross plan
finish(b,EAVE,TOTAL,evidence='2st+attic red-brick Queen Anne/Eastlake, 33x44ft widest, irregular cross plan (footprint rectangle fills notches - caveat), steep mixed roof central A-roof ridge 13ft above attic floor +5 gables/hips, front slanted bay, east square bays, NW 2nd-floor balcony over entry, front porch tapered columns, 3 chimneys; photos NW/SE corners, east bay, balcony (front obscured by trees)',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 11.0')

# independent review (separate agent, did not sculpt tranche 16): steep mixed roof with central A-roof and multiple small gables read as a plain gable over a rectangle; added a front cross-gable pediment, a third dormer and the second front bay.
