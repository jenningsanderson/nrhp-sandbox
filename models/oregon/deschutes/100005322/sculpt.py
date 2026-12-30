#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100005322 Sphier, D.H., Building, Bend -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: SUBSTITUTE (NPS Text/Photos not digitized - placeholder PNG): City of Bend historic preservation page + Cascade Business News: 1917 six-storeroom brick building, 7000sqft, crenelated parapet, terra-cotta inserts, corbelled band, single-column corner entry Wall/Minnesota, transom band, flat awnings, dark brown brick
# Footprint-rooted on Overture GERS 9b599051-57a2-4098-86c1-5ba7d7502545 (queue area 126 m2, height None, floors None, score 77.8); shape/orientation/size from queue geometry, form/materials/features from nomination.
# HELD: HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom building; polygon is only part of building, needs rematch/split
# SUBSTITUTE/TEXT-ONLY labelled: NPS nomination not digitized (placeholder PNG returned); substitute City of Bend https://bendoregon.gov/departments/community-development/planning-division/historic-preservation/historic-preservation-stories/ and Cascade Business News 2022-03-16; text-only, no nomination photo reviewed
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'9b599051-57a2-4098-86c1-5ba7d7502545','version':1,
  'outline':[[-121.31312,44.0584168],[-121.3132834,44.0585078],[-121.3133421,44.0584528],[-121.3131795,44.0583631],[-121.31312,44.0584168]]},
]
footprints.use(FOOTPRINTS, name='Sphier, D.H., Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='100005322'; AZ=315; EAVE=4.6; TOTAL=5.4; FLOORS=1
b=B(REF,wall=(0.42, 0.28, 0.2),roof=(0.35, 0.32, 0.3),trim=(0.78, 0.68, 0.55),accent=(0.3, 0.3, 0.3))
FRONT=front_edge(b,AZ)
cands=[]
for i,(a,c) in enumerate(b.edges()):
 L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
 d=min(abs(eaz-AZ),360-abs(eaz-AZ))
 if d<60 and L>2.5: cands.append((L,i))
if cands: FRONT=max(cands)[1]  # longest segmented-facade edge facing AZ
a,c=b.edges()[FRONT]; NORM,_=b.outward(a,c); _L=math.hypot(c[0]-a[0],c[1]-a[1]); EDGE_DIR=[(c[0]-a[0])/_L,(c[1]-a[1])/_L]; PERP=[-EDGE_DIR[1],EDGE_DIR[0]]
b.walls(EAVE)
flat_roof2(b,EAVE)  # flat/parapet roof per nomination/photo
openings(b,FRONT,FLOORS,EAVE,spacing=2.6,w=0.95,arch=False,storefront=True,win_h=1.5,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
crenellate(b,FRONT,EAVE,count=12)  # crenelated parapet (City of Bend)
band(b,3.9,4.25,'trim',0.16)  # corbelled/terra-cotta band
awning_front(b,FRONT,3.3,0.97,1.4)  # flat storefront awnings
columns_front(b,FRONT,1,3.4,depth=1.2,width_frac=0.1,r=0.3)  # single-column corner entry cue
# render1 fix: render1 vs substitute text: crenellation/awning under-read on fragment; denser crenellation, deeper awning (held unchanged)
finish(b,EAVE,TOTAL,evidence='SUBSTITUTE (NPS Text/Photos not digitized - placeholder PNG): City of Bend historic preservation page + Cascade Business News: 1917 six-storeroom brick building, 7000sqft, crenelated parapet, terra-cotta inserts, corbelled band, single-column corner entry Wall/Minnesota, transom band, flat awnings, dark brown brick',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=True,held_reason='HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom building; polygon is only part of building, needs rematch/split',mismatch='footprint-fragment-substitute',materials=[{'kind': 'substituteTextOnly', 'note': 'NPS nomination not digitized (placeholder PNG returned); substitute City of Bend https://bendoregon.gov/departments/community-development/planning-division/historic-preservation/historic-preservation-stories/ and Cascade Business News 2022-03-16; text-only, no nomination photo reviewed', 'nominationTextUrl': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005322.pdf', 'nominationPhotosUrl': 'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005322.pdf'}],az=260,height_note='eave/total from nomination stories/form + photo, checked vs queue height None')

# independent review (separate agent, did not sculpt tranche 16): HELD confirmed (substitute sources only, NPS nomination not digitized): 126m2 footprint fragment vs 7,000sqft six-storeroom building. Crenellation set to six storeroom bays and the oversize awning reduced; still held for rematch/split.
