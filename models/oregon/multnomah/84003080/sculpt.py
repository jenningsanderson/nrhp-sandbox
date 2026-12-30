#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003080 Harmon-Neils House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st red-brick Craftsman/Colonial Revival (Doyle), modified rectangle 27x56ft E-W (footprint incl south piazza/sleeping porch), slate gabled roof + slate gable ends, shed dormers slate walls, symmetrical north facade central Tuscan-column entry porch flat copper roof, segmental-arch ground openings, concrete belt course, east/west brick chimneys; photos looking SW, entry, south piazza
# Footprint-rooted on Overture GERS 6cecd7c1-859b-46c4-b1a8-430396430946 (queue area 221 m2, height 8.9, floors 3, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'6cecd7c1-859b-46c4-b1a8-430396430946','version':1,
  'outline':[[-122.7052111,45.5293263],[-122.7052116,45.529339],[-122.7052784,45.5293397],[-122.7052779,45.5293269],[-122.7053448,45.5293266],[-122.7053455,45.529308],[-122.7053859,45.5293082],[-122.7053856,45.5292309],[-122.7052324,45.5292309],[-122.7052329,45.5292064],[-122.7051507,45.529206],[-122.7051502,45.5292295],[-122.7051418,45.5292297],[-122.7051414,45.5293266],[-122.7052111,45.5293263]]},
]
footprints.use(FOOTPRINTS, name='Harmon-Neils House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='84003080'; AZ=0; EAVE=7.0; TOTAL=9.8; FLOORS=2
b=B(REF,wall=(0.5, 0.27, 0.2),roof=(0.34, 0.33, 0.32),trim=(0.9, 0.86, 0.76),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=True,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
columns_front(b,FRONT,2,3.7,depth=1.8,width_frac=0.34,r=0.4)  # Tuscan entry porch columns + entablature
dormers_front(b,FRONT,3,EAVE,TOTAL)  # long shed dormer read on north roof (photo)
band(b,3.35,3.6,'trim',0.12)  # concrete belt course at first-floor line
balconies_front(b,FRONT,2,EAVE,count=1)  # sleeping-porch/balcony mass hint (south in text, surface cue)
chimneys(b,2,TOTAL+1.0)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: Tuscan entry porch too shallow/hidden; deepened/widened columns, raised end chimneys
finish(b,EAVE,TOTAL,evidence='2.5st red-brick Craftsman/Colonial Revival (Doyle), modified rectangle 27x56ft E-W (footprint incl south piazza/sleeping porch), slate gabled roof + slate gable ends, shed dormers slate walls, symmetrical north facade central Tuscan-column entry porch flat copper roof, segmental-arch ground openings, concrete belt course, east/west brick chimneys; photos looking SW, entry, south piazza',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.9')

# independent review (separate agent, did not sculpt tranche 16): Tuscan entry columns floated detached from the facade and the long shed dormer read as one small dormer; pulled the portico in to the wall and modelled the dormer's three-window rhythm.
