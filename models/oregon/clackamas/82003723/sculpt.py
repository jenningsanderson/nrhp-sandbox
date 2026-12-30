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
 {'gersId':'20ac0c30-af69-43a4-b466-362de9100017','version':2,
  'outline':[[-122.604916,45.3547104],[-122.6048432,45.3547195],[-122.6048223,45.354709],[-122.6047515,45.3547785],[-122.6048027,45.3548042],[-122.6047553,45.3548507],[-122.6047436,45.3548449],[-122.6047331,45.3548552],[-122.6046957,45.3548364],[-122.604675,45.3548567],[-122.6047132,45.3548759],[-122.604698,45.3548908],[-122.6047477,45.3549159],[-122.6047348,45.3549286],[-122.6047876,45.3549552],[-122.6048022,45.3549408],[-122.6048341,45.3549569],[-122.6048388,45.3549671],[-122.6048619,45.3549872],[-122.6048942,45.3549996],[-122.6049308,45.3550024],[-122.6049662,45.3549951],[-122.6049949,45.3549789],[-122.6050125,45.3549561],[-122.605016,45.3549309],[-122.6050282,45.354937],[-122.6050457,45.3549197],[-122.6050501,45.3549219],[-122.6051525,45.3548214],[-122.6050907,45.3547903],[-122.6050684,45.3548121],[-122.6050376,45.3547966],[-122.6050216,45.3548123],[-122.6049304,45.3547665],[-122.604916,45.3547104]]},
]
footprints.use(FOOTPRINTS, name='First Congregational Church of Oregon City')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003723'; AZ=315
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# late Gothic/20thC Gothic church,diagonal radial plan,semicircular Sunday School bow NW,tall pointed stained-glass windows,crenellated parapet,corner tower,photo N/W
b=B(REF,wall=(0.88, 0.82, 0.68),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=9.0; TOTAL=20.1; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,12.5,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.1,arch=True,storefront=False,win_h=1.5)
tower_corner(b,FRONT,side=-1,size=4.2,h=15.0,roof_h=2.0,octagon=True)
crests(b,FRONT,EAVE,8)
# Independent review (separate agent, did not sculpt): octagonal corner tower raised to 66ft (TOTAL 12.5->20.1), tall lancet band and crenellated parapet added per N/W photo/Sec7
tower_corner(b,FRONT,side=-1,size=4.4,h=17.6,roof_h=2.5,octagon=True)
panels(b,FRONT,6,1.0,7.6,w=0.9,arch=True)
crenellate(b,FRONT,EAVE,16)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['late Gothic/20thC Gothic church,diagonal radial plan,semicircular Sunday School bow NW,tall pointed stained-glass windows,crenellated parapet,corner tower,photo N/W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 315'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
