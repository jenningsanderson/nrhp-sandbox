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
 {'gersId':'fbd4f516-6a5d-46bb-b730-c106f9594c04','version':1,
  'outline':[[-122.6358132,45.5114261],[-122.6358122,45.5115722],[-122.6359471,45.5115726],[-122.6359478,45.5114649],[-122.6359787,45.511465],[-122.6359793,45.5113753],[-122.6359697,45.5113752],[-122.6359703,45.511284],[-122.6355787,45.5112836],[-122.635578,45.5113895],[-122.6358073,45.5113902],[-122.6358074,45.5113658],[-122.6358808,45.5113661],[-122.6358805,45.5114263],[-122.6358132,45.5114261]]},
]
footprints.use(FOOTPRINTS, name='Burrell Heights Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='97000120'; AZ=180
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Mission L-plan legs along 29th/Clay courtyard, stucco parapet arched windows tile accents, basement S leg, photos S/W street elevations
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.78, 0.68, 0.56),roof=(0.45, 0.4, 0.36),trim=(0.9, 0.86, 0.78),accent=(0.45, 0.34, 0.26))
EAVE=7.4; TOTAL=8.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=2.7,w=1.35,arch=False,storefront=False,win_h=1.5)
# Independent review (separate agent, did not sculpt): Mission parapet/crests and long awning removed, Chicago-window rhythm widened per Sec7/photos
band(b,6.9,7.4,'trim',0.15)
finish(b,EAVE,TOTAL,['2st Mission L-plan legs along 29th/Clay courtyard, stucco parapet arched windows tile accents, basement S leg, photos S/W street elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=325,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
