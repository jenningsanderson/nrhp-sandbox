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
 {'gersId':'1e204a38-1acb-4d7d-a8e5-e8c1748c9b82','version':2,
  'outline':[[-123.3448698,43.2066841],[-123.3449741,43.2065175],[-123.344832,43.2064702],[-123.3447277,43.2066369],[-123.3448698,43.2066841]]},
]
footprints.use(FOOTPRINTS, name='Methodist Episcopal Church South')
from _t10_helpers import *
from _oregon_finish import finish
REF='85001179'; AZ=315
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# stucco cast-concrete 20thC Gothic church,corner entry tower (belfry removed 1953, modelled low pinnacled cap),flat buttresses,pointed-arch stained glass hood moulds,photo NW historic with belfry
b=B(REF,wall=(0.88, 0.82, 0.68),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.0; TOTAL=10.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,10.0,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.6,w=1.2,arch=True,storefront=False,win_h=1.5)
tower_corner(b,FRONT,side=1,size=3.8,h=9.0,roof_h=1.6)
crests(b,FRONT,EAVE,5)
# Independent review (separate agent, did not sculpt): corner tower crenellated cap/pinnacles and tall lancet band added per NW historic photo/Sec7 (belfry removed 1953, low cap kept)
crenellate(b,FRONT,9.0,8)
panels(b,FRONT,8,1.2,4.6,w=1.4,arch=True)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['stucco cast-concrete 20thC Gothic church,corner entry tower (belfry removed 1953, modelled low pinnacled cap),flat buttresses,pointed-arch stained glass hood moulds,photo NW historic with belfry','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 315'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
