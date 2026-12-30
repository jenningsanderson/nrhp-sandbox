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
 {'gersId':'bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41','version':2,
  'outline':[[-123.0317577,44.9299873],[-123.0317878,44.9300342],[-123.031844,44.9300161],[-123.0318127,44.9299674],[-123.0318408,44.9299208],[-123.0318422,44.9298924],[-123.0318625,44.9298518],[-123.0317739,44.9298296],[-123.0317648,44.9298478],[-123.0317438,44.9298426],[-123.0316919,44.9299465],[-123.0317169,44.9299527],[-123.0317061,44.9299744],[-123.0317577,44.9299873]]},
]
footprints.use(FOOTPRINTS, name='Port, Dr. Luke A., House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='73001581'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1894 Queen Anne Deepwood 2st+observatory, clapboard/shingle strata, complex gable/hip roofs, square bell-cast steeple tower, veranda/porte-cochere, dressed-stone S chimney with round-arch stained glass; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.5, 0.42, 0.34))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=8; TOTAL=15; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); band(b,0,1.0,'stone',0.12); b.gable_roof(EAVE,12)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.0,arch=True,win_h=1.6)
tower_corner(b,FRONT,0,5.0,12.5,4.8)
porch_front(b,FRONT,0.8,2.6,3.4,5); bay_front(b,FRONT,2,EAVE,0.3,2.8); chimneys(b,1,13)
# Independent review (separate agent, did not sculpt): bell-cast observatory tower enlarged, veranda widened, dressed-stone chimney added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _mx,_my=(_a[0]+_c[0])/2,(_a[1]+_c[1])/2
b.box('stone',_mx+_n[0]*0.5,_my+_n[1]*0.5,0,12.5,1.8,1.0,yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]))
finish(b,EAVE,TOTAL,['1894 Queen Anne Deepwood 2st+observatory, clapboard/shingle strata, complex gable/hip roofs, square bell-cast steeple tower, veranda/porte-cochere, dressed-stone S chimney with round-arch stained glass; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
