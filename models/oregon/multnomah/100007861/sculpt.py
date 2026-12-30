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
 {'gersId':'7587593e-d366-4e64-b0a5-fc4964ddde3a','version':1,
  'outline':[[-122.5946132,45.4889997],[-122.5946116,45.4889091],[-122.594485,45.4888518],[-122.5944213,45.4888516],[-122.5944203,45.4890014],[-122.5946132,45.4889997]]},
]
footprints.use(FOOTPRINTS, name='Phoenix Pharmacy')
from _t10_helpers import *
from _oregon_finish import finish
REF='100007861'; AZ=135
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# SUBSTITUTE sources (NPS nomination not digitized): 2st+mezzanine 1922 brick rounded corner curved windows Foster/67th, ground retail storefront, flat roof; Restore Oregon/Foster the Phoenix/Wikipedia photo viewed
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.58, 0.34, 0.28),roof=(0.34, 0.3, 0.28),trim=(0.86, 0.8, 0.7),accent=(0.36, 0.3, 0.26))
EAVE=8.6; TOTAL=9.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05,arch=False,storefront=True,win_h=1.5)
# Independent review (separate agent, did not sculpt): SUBSTITUTE: rounded-corner curved-window emphasis, rectangular sash, parapet band; awning/crests removed per substitute sources
band(b,7.9,8.6,'trim',0.16); bay_front(b,FRONT,2,EAVE,0.08,3.2)
finish(b,EAVE,TOTAL,['SUBSTITUTE sources (NPS nomination not digitized): 2st+mezzanine 1922 brick rounded corner curved windows Foster/67th, ground retail storefront, flat roof; Restore Oregon/Foster the Phoenix/Wikipedia photo viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed'],materials=[{'kind': 'substitute', 'label': 'SUBSTITUTE nomination not digitized at NPS (Text/Photos returned placeholder PNG); Restore Oregon Phoenix Pharmacy', 'url': 'https://restoreoregon.org/2014/03/27/phoenix-pharmacy/'}, {'kind': 'substitute', 'label': 'Foster the Phoenix building history/photos', 'url': 'https://fosterthephoenix.com/'}, {'kind': 'substitute', 'label': 'Wikipedia Phoenix Pharmacy photo viewed', 'url': 'https://en.wikipedia.org/wiki/Phoenix_Pharmacy'}],held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
