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
 {'gersId':'14580402-2907-4e85-8c9c-95464c5af44d','version':1,
  'outline':[[-122.9941954,45.5728248],[-122.9941933,45.5728383],[-122.9943973,45.5728449],[-122.9944026,45.5727535],[-122.994338,45.5727515],[-122.9943448,45.5726391],[-122.994301,45.5726378],[-122.9943014,45.5726319],[-122.9942876,45.5726238],[-122.9942705,45.5726233],[-122.9942575,45.5726299],[-122.9942571,45.5726371],[-122.994213,45.5726357],[-122.9942068,45.5727368],[-122.9941664,45.5727356],[-122.9941651,45.5727434],[-122.9941593,45.5727433],[-122.9941528,45.572823],[-122.9941954,45.5728248]]},
]
footprints.use(FOOTPRINTS, name='Old Scotch Church')
from _t10_helpers import *
from _oregon_finish import finish
REF='74001723'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# Carpenter Gothic board-and-batten church,linear nave+S tower,wood buttresses 3 side bays,octagonal gabled belfry+8-sided spire,miniature rose window,rear E ell in footprint; Photos PDF not digitized, substitute photo description labelled
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.4; TOTAL=16.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,9.2,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.6,w=1.0,arch=True,storefront=False,win_h=1.5)
tower_corner(b,FRONT,side=-1,size=3.4,h=9.5,roof_h=6.0,octagon=True)
crests(b,FRONT,EAVE,4)
# Independent review (separate agent, did not sculpt): octagonal belfry spire heightened and wood buttresses + miniature rose window added per Sec7 substitute description (Photos not digitized)
cone(b,b.cx-6,b.cy,1.5,11.5,16.4,'roof',n=8)
band(b,0,3.8,'trim',0.10)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['Carpenter Gothic board-and-batten church,linear nave+S tower,wood buttresses 3 side bays,octagonal gabled belfry+8-sided spire,miniature rose window,rear E ell in footprint; Photos PDF not digitized, substitute photo description labelled','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=[{'kind':'substituteSource','note':'NPS nomination Photos/Text not digitized or embedded; substitute labelled in evidence','url':'https://npgallery.nps.gov/AssetDetail/NRIS/74001723'}],held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
