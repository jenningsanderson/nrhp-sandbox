#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000447 Roseburg, Oregon, National Guard Armory, Roseburg -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: Tudor roughcast stucco RC armory: south 2st front 35x88.7ft, massive segmental-arch entry portal, castellated octagonal towers flanking + smaller corner towers, cast-stone belt/label trim, north drill hall bow-string/barrel roof buttresses segmental windows; photos south front, east, north drill hall
# Footprint-rooted on Overture GERS 940d76b4-ceef-4c24-b8f2-556064310d79 (queue area 997 m2, height None, floors None, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'940d76b4-ceef-4c24-b8f2-556064310d79','version':2,
  'outline':[[-123.3427557,43.2085159],[-123.3426866,43.2084802],[-123.3426234,43.2085717],[-123.3426516,43.2085834],[-123.3424882,43.2087959],[-123.3425349,43.2088244],[-123.3425255,43.2088322],[-123.3426583,43.2088835],[-123.3426663,43.2088728],[-123.342749,43.2088991],[-123.3429771,43.2086037],[-123.342899,43.2085688],[-123.3429057,43.208557],[-123.3428965,43.2085442],[-123.3428802,43.208537],[-123.3428628,43.2085443],[-123.3428051,43.2085233],[-123.3428026,43.208506],[-123.3427798,43.2084983],[-123.3427557,43.2085159]]},
]
footprints.use(FOOTPRINTS, name='Roseburg, Oregon, National Guard Armory')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='93000447'; AZ=215; EAVE=8.6; TOTAL=12.4; FLOORS=2
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.52, 0.48, 0.42),trim=(0.92, 0.89, 0.82),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
barrel(b,EAVE,TOTAL)  # barrel-vault roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.8,w=1.1,arch=True,storefront=False,win_h=1.8,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
tower_corner(b,FRONT,side=-1,size=6.0,h=12.2,roof_h=0.7,octagon=True)  # castellated octagonal tower flanking entry
tower_corner(b,FRONT,side=1,size=6.0,h=12.2,roof_h=0.7,octagon=True)  # matching octagonal tower
crenellate(b,FRONT,EAVE,count=20)  # castellated parapet
columns_front(b,FRONT,2,5.8,depth=2.4,width_frac=0.28,r=0.7)  # massive entry portal piers
band(b,4.2,4.5,'trim',0.14)  # smooth concrete belt course
# render1 fix: render1 vs photo: octagonal towers/entry portal too small vs barrel drill hall; enlarged towers + portal piers
finish(b,EAVE,TOTAL,evidence='Tudor roughcast stucco RC armory: south 2st front 35x88.7ft, massive segmental-arch entry portal, castellated octagonal towers flanking + smaller corner towers, cast-stone belt/label trim, north drill hall bow-string/barrel roof buttresses segmental windows; photos south front, east, north drill hall',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=0,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')

# independent review (separate agent, did not sculpt tranche 16): castellated octagonal entry towers were dwarfed by the barrel drill hall; enlarged/raised both towers to the parapet line and densified the castellated parapet.
