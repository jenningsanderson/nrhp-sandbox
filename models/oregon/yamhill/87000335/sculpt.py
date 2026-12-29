#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000335 Commercial Club--Stuckey, S. C., Building, Dayton -- MANUAL bespoke sculpt, Oregon tranche 16.
# Evidence read/viewed: 2st brick Commercial Club-Stuckey 60x70ft common bond rowlock/soldier cornice title blocks 1911, stringcourse, 4-bay 2nd 1/1 sash transoms, 3-bay 1st two storefronts flanking central arched entry; photo front + plat map
# Footprint-rooted on Overture GERS b8b16bb9-26c6-4c09-9528-859d21f71ba2 (queue area 1675 m2, height 6.647799491882324, floors None, score 77.4); shape/orientation/size from queue geometry, form/materials/features from nomination.
# HELD: HELD footprint 1675m2/64x53m merged Dayton block shared with neighbouring listings vs 60x70ft (390m2) building; needs split/rematch
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B
from _t10_helpers import *
from _oregon_tranche1_helpers import band,panels,gable_prism,hip_prism,dormer,prism,cone,shed
from _oregon_finish import finish
REF='87000335'; AZ=0; EAVE=7.6; TOTAL=8.4; FLOORS=2
b=B(REF,wall=(0.62, 0.44, 0.36),roof=(0.42, 0.4, 0.38),trim=(0.86, 0.8, 0.7),accent=(0.3, 0.3, 0.3))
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
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=0.95,arch=True,storefront=True,win_h=1.9,door=True)  # bay rhythm/window form from photo+text; secondary elevations inferred plain
band(b,3.8,4.15,'trim',0.16)  # decorative stringcourse
band(b,7.15,7.6,'trim',0.22)  # cornice title-block band
awning_front(b,FRONT,3.6,0.97,1.7)  # storefront awnings
# render1 fix: render1 vs photo (held merged block): storefront awning under-read; deeper awning
finish(b,EAVE,TOTAL,evidence='2st brick Commercial Club-Stuckey 60x70ft common bond rowlock/soldier cornice title blocks 1911, stringcourse, 4-bay 2nd 1/1 sash transoms, 3-bay 1st two storefronts flanking central arched entry; photo front + plat map',gaps='unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable',held=True,held_reason='HELD footprint 1675m2/64x53m merged Dayton block shared with neighbouring listings vs 60x70ft (390m2) building; needs split/rematch',mismatch='footprint-oversize-merged-dayton-block',materials=None,az=215,height_note='eave/total from nomination stories/form + photo, checked vs queue height 6.647799491882324')

# independent review (separate agent, did not sculpt tranche 16): HELD confirmed: 1,675m2/64x53m merged Dayton block vs 60x70ft (390m2) building in Section 7. Opening rhythm set to the documented four-bay second storey and awning reduced; still held for split/rematch.
