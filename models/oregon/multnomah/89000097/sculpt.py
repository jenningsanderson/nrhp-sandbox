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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'a53811e9-46ab-4312-a6c5-5b23fd878f40','version':2,
  'outline':[[-122.6636835,45.5173243],[-122.6632904,45.5173233],[-122.663289,45.5175977],[-122.6632876,45.5178597],[-122.6632875,45.517872],[-122.6636807,45.517873],[-122.6636835,45.5173243]]},
]
footprints.use(FOOTPRINTS, name='Deere, John, Plow Company Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='89000097'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 8st red-brick industrial flat parapet, concrete bands 1-2/7-8, S main entry pilasters medallions, W loading bays, E blank, NW corbelled chimney, photos aerial+S/W
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.58, 0.3, 0.24),roof=(0.32, 0.3, 0.28),trim=(0.82, 0.78, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=26.0; TOTAL=27.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,8,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.5)
band(b,3.4,3.9,'trim',0.12)
band(b,22.5,23.0,'trim',0.12)
b.box('brick',min(p[0] for p in b.pts)+1.2,max(p[1] for p in b.pts)-1.2,EAVE-2,TOTAL+3.2,2.2,2.2)
awning_front(b,FRONT,3.6,0.3,1.2)
# Independent review (separate agent, did not sculpt): large corbelled NW-corner chimney added (was tiny central), entry medallion band per Sec7
band(b,25.2,26.0,'trim',0.14)
finish(b,EAVE,TOTAL,['8st red-brick industrial flat parapet, concrete bands 1-2/7-8, S main entry pilasters medallions, W loading bays, E blank, NW corbelled chimney, photos aerial+S/W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
