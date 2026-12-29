# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _oregon_builder import B,record
from _t10_helpers import *
from _oregon_finish import finish
REF='93000015'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Tudor dark-red clinker brick, half-timbered stucco upper, many-gabled steep shake roof, leaded casements, U-plan, cast-stone doorway recessed porch, photos garden elevations; footprint 690m2 includes wings
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per REVIEW.md
b=B(REF,wall=(0.42, 0.24, 0.2),roof=(0.4, 0.34, 0.28),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.26, 0.22))
EAVE=4.7; TOTAL=9.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.3,1.8,3.0,2)
chimneys(b,2,TOTAL)
dormers_front(b,FRONT,3,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): 1.5st Tudor massing lowered (EAVE 6.4->4.7, TOTAL 12.3->9.9) per Sec7/photo; many-gabled dormers added
band(b,3.1,3.35,'trim',0.14)
finish(b,EAVE,TOTAL,['2st Tudor dark-red clinker brick, half-timbered stucco upper, many-gabled steep shake roof, leaded casements, U-plan, cast-stone doorway recessed porch, photos garden elevations; footprint 690m2 includes wings','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
