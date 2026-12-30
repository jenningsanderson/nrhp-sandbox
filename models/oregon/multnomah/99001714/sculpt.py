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
 {'gersId':'aad94679-9fbb-4b0c-a9fc-fd1fea0eed89','version':2,
  'outline':[[-122.6664379,45.5618817],[-122.6664372,45.5619843],[-122.6667405,45.5619853],[-122.6667411,45.5618799],[-122.6666625,45.5618796],[-122.6666627,45.5618481],[-122.6667437,45.5618484],[-122.6667443,45.5617419],[-122.6664406,45.561741],[-122.66644,45.5618432],[-122.6665642,45.5618436],[-122.666564,45.5618821],[-122.6664379,45.5618817]]},
]
footprints.use(FOOTPRINTS, name='Emerson Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='99001714'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 3st I-plan masonry brick patterns Commercial,fire escapes/balconies W front,regular sash,flat roof parapet,photo front/north+rear court
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=9.6; TOTAL=10.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.2,arch=False,storefront=False,win_h=1.5)
balconies_front(b,FRONT,3,EAVE,5);crests(b,FRONT,EAVE,5);band(b,3.2,3.45,'trim',0.09)
# Independent review (tranche13, separate agent, did not sculpt): cornice band and denser fire-escape balconies added; sash enlarged
band(b,EAVE-0.55,EAVE,'trim',0.16)
finish(b,EAVE,TOTAL,['3st I-plan masonry brick patterns Commercial,fire escapes/balconies W front,regular sash,flat roof parapet,photo front/north+rear court','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
