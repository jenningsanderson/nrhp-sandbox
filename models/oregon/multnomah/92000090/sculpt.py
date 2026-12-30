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
 {'gersId':'bbd35a97-d9d0-41dc-b4cd-7f1abde3b119','version':1,
  'outline':[[-122.6974472,45.5128825],[-122.6973446,45.5130734],[-122.697467,45.5131063],[-122.6974864,45.5130678],[-122.6974963,45.5130705],[-122.6975236,45.5130211],[-122.6976066,45.5130439],[-122.6976496,45.5129658],[-122.6975637,45.5129429],[-122.697578,45.5129153],[-122.6974472,45.5128825]]},
]
footprints.use(FOOTPRINTS, name='Nichols, Dr. A. S., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='92000090'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2.5st Colonial Revival weatherboard shallow hipped roof widows walk,elaborate classical ornament,2st gabled portico,1/1 sash shutters,Palladian dormer,photo E/S
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=7.4; TOTAL=10.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,7.0,2.5,0.54);pediment_front(b,FRONT,EAVE,TOTAL,0.44,0.6);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,2,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): widow's-walk balustrade crests and cornice band added; 2st portico columns widened/deepened
crests(b,FRONT,EAVE,9);band(b,EAVE-0.4,EAVE,'trim',0.15)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival weatherboard shallow hipped roof widows walk,elaborate classical ornament,2st gabled portico,1/1 sash shutters,Palladian dormer,photo E/S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
