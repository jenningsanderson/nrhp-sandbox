#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000578 Reuter, Dr. J. A., House, The Dalles -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Arts&Crafts end-gabled rectangle ~30x45ft +1st hip kitchen, north gabled veranda arcaded railing tapered dwarf columns ashlar piers, SE radiused veranda balcony, drop siding ground/shingles above belt, pebble-dash/stickwork gables broad bracketed eaves, squared bays, large stone/brick chimney cross gable; photos north front stone ground, east, verandas
# Footprint-rooted on Overture GERS 88d8f636-9c27-4f85-8178-8b1134a683c3 (queue area 209 m2, height 8.389620780944824, floors None, score 77.6); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'88d8f636-9c27-4f85-8178-8b1134a683c3','version':4,
  'outline':[[-121.1830723,45.5969278],[-121.1831474,45.5967815],[-121.1829919,45.5967439],[-121.1829543,45.596819],[-121.1829704,45.5968228],[-121.1829382,45.5968978],[-121.1830723,45.5969278]]},
]
footprints.use(FOOTPRINTS, name='Reuter, Dr. J. A., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='97000578'; AZ=0; EAVE=7.2; TOTAL=10.4; FLOORS=2
b=B(REF,wall=(0.78, 0.72, 0.64),roof=(0.42, 0.38, 0.34),trim=(0.9, 0.87, 0.8),accent=(0.55, 0.5, 0.44))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=0.95,arch=False,storefront=False,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
band(b,3.35,3.65,'trim',0.12)  # stone/ashlar ground storey in photo
porch_front(b,FRONT,0.96,3.4,3.7,6)  # north gabled veranda
pediment_front(b,FRONT,3.6,5.0,width_frac=0.55,depth=2.6)  # veranda gable
bay_front(b,FRONT,2,EAVE,side=0.78,size=3.2)  # squared window bay
balconies_front(b,FRONT,2,EAVE,count=1)  # upper veranda/balcony railing
chimneys(b,2,TOTAL+1.0)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: north veranda too shallow; deepened veranda, raised chimneys
finish(b,EAVE,TOTAL,evidence='2.5st Arts&Crafts end-gabled rectangle ~30x45ft +1st hip kitchen, north gabled veranda arcaded railing tapered dwarf columns ashlar piers, SE radiused veranda balcony, drop siding ground/shingles above belt, pebble-dash/stickwork gables broad bracketed eaves, squared bays, large stone/brick chimney cross gable; photos north front stone ground, east, verandas',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.389620780944824')

# independent review (separate agent, did not sculpt tranche 16): solid stone band wrapped the whole ground storey; Section 7/photo have drop siding with ashlar porch piers only. Removed the stone wrap for a trim belt and kept the gabled veranda.
