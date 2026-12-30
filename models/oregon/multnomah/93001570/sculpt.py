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
 {'gersId':'2ecdbf93-a7e0-4d81-99df-2b3184e2f53d','version':1,
  'outline':[[-122.6985289,45.5243203],[-122.699061,45.5243143],[-122.698913,45.5241804],[-122.698855,45.5241279],[-122.6985203,45.5241339],[-122.6985246,45.5242271],[-122.6985289,45.5243203]]},
]
footprints.use(FOOTPRINTS, name='Packard Service Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='93001570'; AZ=88
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Packard Service 2st 23rd Ave/1st Westover trapezoidal,RC brick Flemish bond English-bond reds,herringbone spandrels diamond tile panels,parapet cement cap cast-stone balls,raised center parapet,3 divisions wide windows,photo E facade
b=B(REF,wall=(0.56, 0.36, 0.3),roof=(0.4, 0.37, 0.34),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=7.4; TOTAL=8.1; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=4.6,w=1.05,arch=False,storefront=True,win_h=2.0)
crests(b,FRONT,7.85,5)
band(b,6.9,7.45,'trim',0.16)
# Independent review (separate agent, did not sculpt): raised center parapet crest row reduced to cast-stone balls scale, stronger cap band
band(b,7.4,7.85,'trim',0.2)
finish(b,EAVE,TOTAL,['Packard Service 2st 23rd Ave/1st Westover trapezoidal,RC brick Flemish bond English-bond reds,herringbone spandrels diamond tile panels,parapet cement cap cast-stone balls,raised center parapet,3 divisions wide windows,photo E facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 88'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=45,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
