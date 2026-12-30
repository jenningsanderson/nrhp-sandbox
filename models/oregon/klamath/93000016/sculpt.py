#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000016 Mills, Warren, House, Klamath Falls -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 1.5st Eastlake cottage wood frame daylight basement, gable/hip roofs, SE asymmetrical facade centred entry recessed between slanted bay and screened porch, turned porch columns, imbricated/fishscale gable shingles sunburst frieze basketweave, hooded bracketed square east bay; photos front SE, bay detail, east side
# Footprint-rooted on Overture GERS 710d2ff8-0aaf-4523-83ea-1fe9e57d8ea6 (queue area 146 m2, height 5.338195323944092, floors None, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'710d2ff8-0aaf-4523-83ea-1fe9e57d8ea6','version':2,
  'outline':[[-121.7880111,42.2229276],[-121.7880791,42.2228486],[-121.7879361,42.2227816],[-121.7878681,42.2228616],[-121.7880111,42.2229276]]},
]
footprints.use(FOOTPRINTS, name='Mills, Warren, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='93000016'; AZ=135; EAVE=4.8; TOTAL=8.4; FLOORS=1
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.3, 0.3, 0.3))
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
bay_front(b,FRONT,2,EAVE,side=0.28,size=3.2)  # slanted front bay
porch_front(b,FRONT,0.7,3.1,3.4,5)  # screened porch turned columns
pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.55,depth=0.9)  # fishscale front gable
band(b,4.35,4.8,'accent',0.1)  # sunburst frieze band
chimneys(b,1,TOTAL+0.9)  # chimney count from photo/text, seated on roof
# render1 fix: render1 vs photo: slanted bay detached from facade, porch shallow, chimney buried; repositioned bay onto facade, deepened porch, raised chimney
finish(b,EAVE,TOTAL,evidence='1.5st Eastlake cottage wood frame daylight basement, gable/hip roofs, SE asymmetrical facade centred entry recessed between slanted bay and screened porch, turned porch columns, imbricated/fishscale gable shingles sunburst frieze basketweave, hooded bracketed square east bay; photos front SE, bay detail, east side',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=False,held_reason=None,mismatch=None,materials=None,az=80,height_note='eave/total from nomination stories/form + photo, checked vs queue height 5.338195323944092')

# independent review (separate agent, did not sculpt tranche 16): openings modelled two full floors on a 1.5-storey cottage over a daylight basement, doubling the facade rows; set one opening floor, slanted bay/screened porch retained.
