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
 {'gersId':'07a5bde3-593d-4fc8-a073-846b69485cad','version':1,
  'outline':[[-121.5124702,45.7094978],[-121.5128229,45.7094995],[-121.5128249,45.7092836],[-121.5124425,45.7092818],[-121.5124407,45.7094829],[-121.5124658,45.7094956],[-121.5124702,45.7094978]]},
]
footprints.use(FOOTPRINTS, name='Waucoma Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='81000484'; AZ=45
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3-4st brick hotel 84x100ft after L addition,beveled NE corner entrance,segmental-arch upper windows,corbelled parapet flat roof,storefront ground floor,verandas removed 1911,photo corner
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13.5; TOTAL=14.3; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,4,EAVE,spacing=3.4,w=1.1,arch=True,storefront=True,win_h=1.5)
band(b,10.0,10.4,'trim',0.12)
crests(b,FRONT,EAVE,7)
awning_front(b,FRONT,3.6,0.85,1.5)
# Independent review (separate agent, did not sculpt): corbelled parapet balustrade, storefront band and corner awning added per corner photo/Sec7 (beveled NE entrance, verandas removed)
crenellate(b,FRONT,EAVE,16)
panels(b,FRONT,8,0.35,3.1,w=1.4,arch=True)
awning_front(b,FRONT,3.7,0.92,1.7)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3-4st brick hotel 84x100ft after L addition,beveled NE corner entrance,segmental-arch upper windows,corbelled parapet flat roof,storefront ground floor,verandas removed 1911,photo corner','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 45'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
