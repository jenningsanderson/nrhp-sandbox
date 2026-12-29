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
REF='96000628'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 3st Queen Anne siding1st cedar shingle upper, S L porch wrap W turned posts balustrade, bay ornate gable, granite foundation, steep tower/gables in photo S front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per REVIEW.md
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.5, 0.42, 0.34))
EAVE=7.4; TOTAL=11.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,-1,3.8,10.8,3.8,mat='wall',octagon=False)
porch_front(b,FRONT,0.9,2.6,3.4,7)
bay_front(b,FRONT,2,EAVE,0.25,2.7)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): square tower moved/enlarged to front, L porch widened per Sec7/S photo
finish(b,EAVE,TOTAL,['3st Queen Anne siding1st cedar shingle upper, S L porch wrap W turned posts balustrade, bay ornate gable, granite foundation, steep tower/gables in photo S front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
