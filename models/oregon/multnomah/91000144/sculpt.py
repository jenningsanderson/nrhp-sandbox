#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000144 Ayer, W. B., House, Portland -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2.5st Jacobethan brick, ~62x100ft stated (footprint 604m2 incl side/rear additions), steep parapeted gables cast-stone coping, symmetrical east front twin end gables + central parapeted dormers, 8/8 sash, 5 tall diagonal brick chimneys, flat-roof side wings; photos east/south/north/entry
# Footprint-rooted on Overture GERS 607531cd-0627-47f1-9a25-eb9772d1973f (queue area 604 m2, height 8.9, floors 2, score 77.9); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'607531cd-0627-47f1-9a25-eb9772d1973f','version':1,
  'outline':[[-122.6908737,45.5288756],[-122.6911349,45.5288689],[-122.6911345,45.528862],[-122.6911254,45.5286867],[-122.6911862,45.5286852],[-122.6911816,45.5285959],[-122.6909471,45.5286019],[-122.6909499,45.5286557],[-122.690922,45.5286565],[-122.6908685,45.5286578],[-122.6908714,45.5287134],[-122.6908924,45.5287128],[-122.6908956,45.5287758],[-122.6908686,45.5287765],[-122.6908737,45.5288756]]},
]
footprints.use(FOOTPRINTS, name='Ayer, W. B., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='91000144'; AZ=90; EAVE=7.2; TOTAL=10.6; FLOORS=2
b=B(REF,wall=(0.48, 0.26, 0.2),roof=(0.3, 0.29, 0.28),trim=(0.85, 0.8, 0.7),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.6,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
pediment_front(b,FRONT,EAVE,TOTAL+0.1,width_frac=0.58,depth=1.0)  # central parapeted dormer/gable over recessed entry bay
dormers_front(b,FRONT,3,EAVE,TOTAL)  # flanking gable dormers
columns_front(b,FRONT,2,3.2,depth=1.0,width_frac=0.22,r=0.24)  # classical entry surround/portico in entry photo
band(b,7.0,7.35,'trim',0.16)  # cast-stone coping/cornice line
chimneys(b,4,TOTAL+1.3)  # chimney count/placement from photo/text, seated on roof
# render1 fix: render1 vs photo: twin/central parapeted gables and tall chimneys under-read; 3 dormers, larger central gable, chimneys raised
bay_front(b,FRONT,2,EAVE,side=0.16,size=3.6)  # independent review: north end gable bay
bay_front(b,FRONT,2,EAVE,side=0.84,size=3.6)  # independent review: south end gable bay
finish(b,EAVE,TOTAL,evidence='2.5st Jacobethan brick, ~62x100ft stated (footprint 604m2 incl side/rear additions), steep parapeted gables cast-stone coping, symmetrical east front twin end gables + central parapeted dormers, 8/8 sash, 5 tall diagonal brick chimneys, flat-roof side wings; photos east/south/north/entry',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=125,height_note='eave/total from nomination stories/form + photo, checked vs queue height 8.9')

# independent review (separate agent, did not sculpt tranche 16): symmetrical east front has twin parapeted end gables flanking the central dormer; render2 showed only the central pediment. Added projecting end bays under the twin gables.
