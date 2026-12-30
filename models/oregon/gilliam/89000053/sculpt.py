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
 {'gersId':'f532c626-b2fe-4d39-a9fb-ac9f59748727','version':2,
  'outline':[[-120.1848987,45.2342596],[-120.1849013,45.2343994],[-120.1852902,45.2343975],[-120.1854163,45.2343946],[-120.1854137,45.2342548],[-120.1848987,45.2342596]]},
]
footprints.use(FOOTPRINTS, name='Barker, S. B., Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='89000053'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Italianate painted brick E Main front 50x90ft +1st warehouse additions W (overall 50x133), 4 storefront bays central recessed entry, segmental-arch upper windows corbeled band/cornice parapet, awning, photo S elevation additions
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.66, 0.5, 0.42),roof=(0.34, 0.3, 0.28),trim=(0.88, 0.84, 0.76),accent=(0.38, 0.3, 0.24))
EAVE=8.2; TOTAL=8.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=2.7,w=0.95,arch=True,storefront=True,win_h=1.9)
awning_front(b,FRONT,3.7,0.92,1.5)
crests(b,FRONT,EAVE,4)
# Independent review (separate agent, did not sculpt): paired segmental-arch upper windows enlarged, corbelled cornice band per Sec7 (building photos later in PDF)
band(b,7.55,8.2,'trim',0.16)
finish(b,EAVE,TOTAL,['2st Italianate painted brick E Main front 50x90ft +1st warehouse additions W (overall 50x133), 4 storefront bays central recessed entry, segmental-arch upper windows corbeled band/cornice parapet, awning, photo S elevation additions','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
