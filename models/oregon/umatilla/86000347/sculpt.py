#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86000347 Johnson--Ellis House, Pendleton -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st Queen Anne 35x56ft crossed gables 45deg L open NW octagonal cupola over recessed porch, west principal facade, greenish-gold two shades white trim reddish sashes, shingle gables, hip bays south/east, rear kitchen/bedroom wings, basalt foundation, slender corbelled chimney; photos west facade, upper west/north/south, east rear
# Footprint-rooted on Overture GERS 5e88509c-721e-4575-ac8f-9e4ec257d916 (queue area 192 m2, height 6.132861614227295, floors None, score 77.5); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'5e88509c-721e-4575-ac8f-9e4ec257d916','version':2,
  'outline':[[-118.7845757,45.6719324],[-118.7845283,45.6718582],[-118.7844415,45.6718852],[-118.7844352,45.6718752],[-118.7843672,45.6718964],[-118.7843728,45.6719052],[-118.7843304,45.6719184],[-118.7843893,45.6720107],[-118.7845623,45.6719568],[-118.7845757,45.6719324]]},
]
footprints.use(FOOTPRINTS, name='Johnson--Ellis House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='86000347'; AZ=270; EAVE=5.6; TOTAL=9.6; FLOORS=2
b=B(REF,wall=(0.72, 0.64, 0.42),roof=(0.4, 0.36, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.45, 0.3, 0.22))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
b.gable_roof(EAVE,TOTAL,axis=PERP)  # front-facing gable per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
tower_corner(b,FRONT,side=1,size=2.6,h=7.8,roof_h=2.6,octagon=True)  # octagonal cupola/turret over NW porch
porch_front(b,FRONT,0.88,3.1,3.4,5)  # recessed front porch under cupola
pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.62,depth=0.8)  # west cross gable shingle read
band(b,0,0.7,'stone',0.12)  # black basalt foundation
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: cupola read as silo, porch small; slimmed/tallened octagonal cupola, widened porch, raised chimney
finish(b,EAVE,TOTAL,evidence='1.5st Queen Anne 35x56ft crossed gables 45deg L open NW octagonal cupola over recessed porch, west principal facade, greenish-gold two shades white trim reddish sashes, shingle gables, hip bays south/east, rear kitchen/bedroom wings, basalt foundation, slender corbelled chimney; photos west facade, upper west/north/south, east rear',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=305,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.132861614227295')

# independent review (separate agent, did not sculpt tranche 16): octagonal cupola over the recessed NW porch rendered as a solid round tower to the ground; reduced its diameter/height so it reads as a cupola over the porch, crossed gables retained.
