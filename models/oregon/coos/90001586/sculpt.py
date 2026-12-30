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
 {'gersId':'728076b7-1a4d-422c-ba77-b20942e75151','version':1,
  'outline':[[-124.1409995,43.0651908],[-124.1411159,43.0652046],[-124.1411344,43.0651231],[-124.141152,43.0650421],[-124.141159,43.0650102],[-124.1410427,43.0649965],[-124.1409995,43.0651908]]},
]
footprints.use(FOOTPRINTS, name='Black, A. H. and Company, Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='90001586'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Italianate brick 34x60ft 28ft tall box,flattened-W rolled roof,S display windows central recessed entry,upper stucco pilasters cornice 3 arched 1/1 hood molds,photo S/NW
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=8.5; TOTAL=9.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,2,EAVE,spacing=4.4,w=1.25,arch=True,storefront=True,win_h=1.5)
crests(b,FRONT,EAVE,4);band(b,4.4,4.65,'trim',0.1)
# Independent review (tranche13, separate agent, did not sculpt): stuccoed upper storey band over brick ground floor added (render all-brick); non-historic awning removed, shopfront spacing widened
band(b,4.65,EAVE,'trim',0.12);band(b,EAVE-0.4,EAVE,'trim',0.16)
finish(b,EAVE,TOTAL,['2st Italianate brick 34x60ft 28ft tall box,flattened-W rolled roof,S display windows central recessed entry,upper stucco pilasters cornice 3 arched 1/1 hood molds,photo S/NW','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
