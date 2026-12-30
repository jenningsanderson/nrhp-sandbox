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
 {'gersId':'99c4a756-c7a5-4325-9cf9-49f8bd6a9881','version':1,
  'outline':[[-122.6609093,45.5178709],[-122.6612253,45.5178688],[-122.661225,45.5178486],[-122.6612234,45.5177311],[-122.6611673,45.5177315],[-122.6609075,45.5177332],[-122.6609093,45.5178709]]},
]
footprints.use(FOOTPRINTS, name="West's Block")
from _t10_helpers import *
from _oregon_finish import finish
REF='80003378'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Italianate brick-veneer wood-frame 48x80ft, E 6-bay segmental-arch 2nd hood moldings, bracketed cornice central pediment modillions, S Alder 8-bay, E shopfronts cast iron, photo E facade
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.7, 0.58, 0.48),roof=(0.34, 0.3, 0.28),trim=(0.4, 0.34, 0.3),accent=(0.36, 0.3, 0.26))
EAVE=8.4; TOTAL=9.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05,arch=True,storefront=True,win_h=1.5)
pediment_front(b,FRONT,EAVE,TOTAL+1.1,0.3,0.7)
crests(b,FRONT,EAVE,6)
# Independent review (separate agent, did not sculpt): central pediment + bracketed cornice enlarged per Sec7/E photo
band(b,7.7,8.4,'trim',0.18)
finish(b,EAVE,TOTAL,['2st Italianate brick-veneer wood-frame 48x80ft, E 6-bay segmental-arch 2nd hood moldings, bracketed cornice central pediment modillions, S Alder 8-bay, E shopfronts cast iron, photo E facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
