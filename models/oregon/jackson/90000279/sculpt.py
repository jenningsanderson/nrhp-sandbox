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
 {'gersId':'b9f37caa-a7ad-42f6-b01b-385fa35fad63','version':3,
  'outline':[[-122.9528164,42.3430254],[-122.9528519,42.3430311],[-122.9528292,42.3431084],[-122.9527945,42.3431028],[-122.9527788,42.3431565],[-122.9530053,42.343193],[-122.9530215,42.3431378],[-122.9529581,42.3431276],[-122.95298,42.3430531],[-122.9530498,42.3430644],[-122.9530656,42.3430106],[-122.9528318,42.3429729],[-122.9528164,42.3430254]]},
]
footprints.use(FOOTPRINTS, name='Bowne, Walter, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='90000279'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Georgian Colonial Revival main block 1.5st N/S wings porches,granite foundation,gable ridge parallel E facade modillion cornice central classical portico,pedimented dormers,photo distant E/sunroom
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.78, 0.72, 0.6))
EAVE=7.0; TOTAL=10.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,6.7,2.4,0.46);pediment_front(b,FRONT,EAVE,TOTAL,0.5,0.7);dormers_front(b,FRONT,3,EAVE,TOTAL);chimneys(b,2,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): classical portico columns taller/deeper/wider, pediment widened, third pedimented dormer
band(b,EAVE-0.4,EAVE,'trim',0.13)
finish(b,EAVE,TOTAL,['2st Georgian Colonial Revival main block 1.5st N/S wings porches,granite foundation,gable ridge parallel E facade modillion cornice central classical portico,pedimented dormers,photo distant E/sunroom','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
