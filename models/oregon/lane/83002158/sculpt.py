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
REF='83002158'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Craftsman ornamental cast concrete block rect 30x75ft axis E-W hip bell-cast eaves outriggers hip dormers each slope faces W Oak, photos W; HELD footprint 354m2 vs 209m2 plan, point 16.7m away
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.72, 0.68, 0.62),roof=(0.36, 0.34, 0.32),trim=(0.9, 0.87, 0.8),accent=(0.45, 0.42, 0.38))
EAVE=7.2; TOTAL=11.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.9,2.7,3.6,7)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): HELD confirmed: encircling porch/deck enlarged per Sec7/photos; footprint contradiction stands
balconies_front(b,FRONT,2,EAVE,3)
finish(b,EAVE,TOTAL,['2.5st Craftsman ornamental cast concrete block rect 30x75ft axis E-W hip bell-cast eaves outriggers hip dormers each slope faces W Oak, photos W; HELD footprint 354m2 vs 209m2 plan, point 16.7m away','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 354m2 vs nomination 30x75ft=209m2 and NRHP point 16.7m from footprint; likely merges porch/neighbouring volume, rematch/split needed',mismatch='HELD footprint 354m2 vs nomination 30x75ft=209m2 and NRHP point 16.7m from footprint; likely merges porch/neighbouring volume, rematch/split needed',az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
