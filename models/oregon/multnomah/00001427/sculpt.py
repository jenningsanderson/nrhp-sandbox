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
REF='00001427'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 3st brick south wing+central entry bay gable, cupola cast-stone arches copper roof, symmetrical wings parapets Palladian 3rd belt course 12/12 awning windows quoins, courtyard N; footprint 2073m2 complex wings, photos S front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.58, 0.36, 0.3),roof=(0.34, 0.32, 0.3),trim=(0.88, 0.84, 0.76),accent=(0.4, 0.46, 0.44))
EAVE=10.0; TOTAL=12.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=1.5)
pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.2,0.8)
dome(b,(b.edges()[FRONT][0][0]+b.edges()[FRONT][1][0])/2-b.outward(*b.edges()[FRONT])[0][0]*3,(b.edges()[FRONT][0][1]+b.edges()[FRONT][1][1])/2-b.outward(*b.edges()[FRONT])[0][1]*3,1.9,TOTAL,TOTAL+2.4)
# Independent review (separate agent, did not sculpt): DEMOTED held: heights corrected toward S wing 35ft/W wing 42ft (EAVE 11.5->10.0,TOTAL 17.3->12.8), cupola placed on S central bay; footprint 2073m2 U-plan includes north block beyond nomination L-shaped S+W wings (~1000m2 expected) - merged/rematch
band(b,6.6,6.95,'trim',0.16)
finish(b,EAVE,TOTAL,['3st brick south wing+central entry bay gable, cupola cast-stone arches copper roof, symmetrical wings parapets Palladian 3rd belt course 12/12 awning windows quoins, courtyard N; footprint 2073m2 complex wings, photos S front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD independent review: footprint 2073m2 U-plan includes north block beyond nomination L-shaped south (35ft) + west (42ft) wings; expected footprint ~1000m2 from 36,000sqft/3-4st - merged volume, rematch/split needed',mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
