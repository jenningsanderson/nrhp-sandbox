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
 {'gersId':'a6dd5b42-bcb4-4bb0-b255-320fe7b511c5','version':4,
  'outline':[[-122.978406,45.2118176],[-122.9784558,45.2118352],[-122.9784682,45.2118178],[-122.9785174,45.2118352],[-122.9785608,45.2118187],[-122.9785909,45.2117728],[-122.978575,45.2117437],[-122.9785343,45.2117293],[-122.9785475,45.2117107],[-122.978442,45.2116734],[-122.9784628,45.2116422],[-122.9783603,45.2116055],[-122.9783374,45.2116346],[-122.9781845,45.2115805],[-122.9781507,45.211628],[-122.9781227,45.2116181],[-122.9781095,45.2116366],[-122.9780985,45.2116521],[-122.9781263,45.2116619],[-122.9780949,45.2117059],[-122.9782535,45.211762],[-122.9782251,45.2118019],[-122.9783291,45.2118387],[-122.9783358,45.2118294],[-122.9783852,45.2118469],[-122.978406,45.2118176]]},
]
footprints.use(FOOTPRINTS, name='St. Paul Roman Catholic Church')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='79002098'; AZ=135
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1846 brick Gothic Revival cruciform church nave 45x100ft transepts, steep gable, pointed-arch openings wood tracery, 1898 SE vestibule/belfry 92ft spire with cross, rose window, buttresses; photos viewed
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.36, 0.34, 0.32),trim=(0.88, 0.85, 0.78),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=8; TOTAL=29.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,13)
openings(b,FRONT,1,EAVE,spacing=4.0,w=1.3,arch=True,win_h=3.2)
ax=b._axis(); tx,ty=b.cx+ax[0]*13,b.cy+ax[1]*13
prism(b,tx,ty,2.6,0,17,'wall',n=4,phase=math.radians(45)); cone(b,tx,ty,3.0,17,28,'roof',n=8)
b.box('accent',tx,ty,27.6,29.2,0.18,0.18)
# Independent review (separate agent, did not sculpt): rose window arch + entry buttresses added, TOTAL to cross top 29.2 (92ft spire)
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,3.4,3.5,9.5)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
for _t in (0.32,0.68):
 _x=_a[0]+(_c[0]-_a[0])*_t+_n[0]*0.5; _y=_a[1]+(_c[1]-_a[1])*_t+_n[1]*0.5; b.box('stone',_x,_y,0,6.5,1.2,1.0,yaw=_yaw)
finish(b,EAVE,TOTAL,['1846 brick Gothic Revival cruciform church nave 45x100ft transepts, steep gable, pointed-arch openings wood tracery, 1898 SE vestibule/belfry 92ft spire with cross, rose window, buttresses; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form and photos; see evidence')
