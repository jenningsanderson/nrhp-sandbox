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
 {'gersId':'bd89aae8-1665-4aad-b929-1fa0135ce572','version':1,
  'outline':[[-122.6850509,45.5191929],[-122.6853202,45.519264],[-122.6853563,45.5191967],[-122.6853868,45.51914],[-122.6853333,45.5191259],[-122.6854015,45.5189989],[-122.6851858,45.518942],[-122.6850509,45.5191929]]},
]
footprints.use(FOOTPRINTS, name='Villa St. Clara Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='00000449'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 5st+daylight basement Italian Renaissance L-plan 96x70.8ft, rusticated base brick shaft buff-to-burnt-orange, deep pressed-metal cornice modillions dentils, corner 12th/Taylor, photos E/S
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.72, 0.52, 0.38),roof=(0.34, 0.3, 0.28),trim=(0.88, 0.84, 0.76),accent=(0.45, 0.32, 0.24))
EAVE=19.5; TOTAL=20.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,6,EAVE,spacing=2.5,w=0.85,arch=False,storefront=False,win_h=1.5)
band(b,0,3.4,'stone',0.16)
band(b,18.6,19.5,'trim',0.22)
awning_front(b,FRONT,3.9,0.34,2.2)
# Independent review (separate agent, did not sculpt): paired window rhythm + deep cornice band + entrance canopy enlarged per Sec7/E photo
band(b,17.9,18.6,'trim',0.2)
finish(b,EAVE,TOTAL,['5st+daylight basement Italian Renaissance L-plan 96x70.8ft, rusticated base brick shaft buff-to-burnt-orange, deep pressed-metal cornice modillions dentils, corner 12th/Taylor, photos E/S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
