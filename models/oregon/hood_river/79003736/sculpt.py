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
 {'gersId':'824a34aa-462b-49a8-902d-3fedec9de7ed','version':2,
  'outline':[[-121.554313,45.711638],[-121.554325,45.711563],[-121.55415,45.711549],[-121.554144,45.711586],[-121.553991,45.711574],[-121.553953,45.71161],[-121.55396,45.711566],[-121.55392,45.711603],[-121.553927,45.711559],[-121.553893,45.711591],[-121.553877,45.711583],[-121.553886,45.711525],[-121.553737,45.711514],[-121.553728,45.711569],[-121.553636,45.711562],[-121.553617,45.711684],[-121.553644,45.711686],[-121.553728,45.71173],[-121.553832,45.711738],[-121.553856,45.711716],[-121.553919,45.711721],[-121.553912,45.711764],[-121.554288,45.711793],[-121.554289,45.711786],[-121.554318,45.711759],[-121.554361,45.711762],[-121.55437,45.711701],[-121.554445,45.711707],[-121.554458,45.711619],[-121.554428,45.711647],[-121.554313,45.711638]]},
]
footprints.use(FOOTPRINTS, name='Columbia Gorge Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='79003736'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 3-4st stucco Italian Villa/Mission hotel,low hipped tile roofs,arched openings,S veranda between ells,square observation tower 100ft with arcades+octagonal mirador,photo SE
b=B(REF,wall=(0.85, 0.75, 0.52),roof=(0.55, 0.35, 0.25),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=11.5; TOTAL=30.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,15.0,mat='roof',hip=True)
openings(b,FRONT,3,EAVE,spacing=3.8,w=1.2,arch=True,storefront=False,win_h=1.5)
tower_corner(b,FRONT,side=-1,size=5.0,h=25.0,roof_h=1.2)
# mirador omitted as separate offset prism in iteration2: tower_corner cap carries observation tower
porch_front(b,FRONT,0.5,2.4,3.4,5)
balconies_front(b,FRONT,3,EAVE,4)
# Independent review (separate agent, did not sculpt): observation tower arcades + octagonal mirador added to reach 100ft tower (TOTAL 30.5 kept) per SE photo/Sec7
tower_corner(b,FRONT,side=-1,size=4.2,h=28.0,roof_h=2.5,octagon=True)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['3-4st stucco Italian Villa/Mission hotel,low hipped tile roofs,arched openings,S veranda between ells,square observation tower 100ft with arcades+octagonal mirador,photo SE','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
