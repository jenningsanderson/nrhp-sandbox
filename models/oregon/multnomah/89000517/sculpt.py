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
 {'gersId':'b22f0e7d-f4af-44d0-9f00-ec835355c130','version':1,
  'outline':[[-122.5989813,45.5258519],[-122.5989797,45.5258734],[-122.5990716,45.5258747],[-122.5990717,45.525859],[-122.5991678,45.5258594],[-122.5991679,45.5258525],[-122.5991846,45.5258487],[-122.5992056,45.5258321],[-122.5992057,45.5258145],[-122.5991697,45.5257909],[-122.5991699,45.5257566],[-122.5990098,45.5257541],[-122.5990082,45.5257903],[-122.5989831,45.5257902],[-122.5989815,45.5258225],[-122.5990066,45.5258226],[-122.599005,45.525852],[-122.5989813,45.5258519]]},
]
footprints.use(FOOTPRINTS, name='Shogren, Fred A., May, and Ann, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='89000517'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2.5st shingle Arts&Crafts English cottage,S pergola porch stone piers diamond panes,2st apsidal W turret conical roof massive stone chimney,gable dormer,photo frontal
b=B(REF,wall=(0.48, 0.42, 0.36),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.78, 0.72, 0.6))
EAVE=7.0; TOTAL=10.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.82,2.4,3.6,6);tower_corner(b,FRONT,-1,3.7,8.3,3.5,octagon=True);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,1,TOTAL+1.5)
# Independent review (tranche13, separate agent, did not sculpt): apsidal turret enlarged/taller with conical cap, pergola porch widened, stone chimney raised (turret was hidden token)
band(b,3.4,3.65,'trim',0.1)
finish(b,EAVE,TOTAL,['2.5st shingle Arts&Crafts English cottage,S pergola porch stone piers diamond panes,2st apsidal W turret conical roof massive stone chimney,gable dormer,photo frontal','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
