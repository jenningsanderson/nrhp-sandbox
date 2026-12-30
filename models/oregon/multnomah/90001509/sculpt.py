# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'1d6f2e3e-3b58-472e-8246-99d0998b226f','version':1,
  'outline':[[-122.6838023,45.5150446],[-122.6841721,45.515143],[-122.6842214,45.5150519],[-122.6842019,45.5150467],[-122.6842249,45.5150042],[-122.6841578,45.5149864],[-122.6841507,45.5149995],[-122.6839546,45.5149473],[-122.6839613,45.5149349],[-122.6838742,45.5149118],[-122.6838023,45.5150446]]},
]
footprints.use(FOOTPRINTS, name='Cumberland Apartments')
from _oregon_helpers import T
from _oregon_finish import finish
REF="90001509";AZ=145
# Text+photos: 1909-10 Jacobethan Cumberland 4st+basement red brick flat,
# east main/north oriels 2-3 floors tripartite, Tudor cast-stone entry,
# belt course, wide cornice stepped parapet C, scored concrete base.
b=B(REF,wall=(0.56,0.32,0.25),roof=(0.38,0.36,0.33),trim=(0.88,0.82,0.70),accent=(0.46,0.34,0.26))
b.colors.update({"glass":(0.34,0.43,0.45),"conc":(0.72,0.68,0.60)})
b.walls(1.4,0,"conc");b.walls(15.2,1.4,"wall")
t=T(b,2.6,1.9,0)
t.slab(0,0,32.5,25.5,15.5,mat="roof",thick=0.3)
for h0,h1 in [(11.35,11.75),(14.55,15.25)]:
 t.box(16.65,0,h0,h1,0.42,25.8,"trim");t.box(0,12.95,h0,h1,33.4,0.42,"trim")
for i,y in enumerate((-8,0,8)):t.box(16.75,y,15.25,16.25-(0.45 if i!=1 else 0),0.5,6.5,"wall")
def oriel(cu,cv,nu,nv):
 for fl in range(2):
  h0=5.0+fl*3.25
  t.box(cu+nu*0.55,cv+nv*0.55,h0,h0+2.75,1.3 if nu else 3.4,3.4 if nu else 1.3,"trim")
  t.panel(cu+nu*1.25,cv+nv*1.25,nu,nv,h0+0.25,h0+2.45,w=2.5)
 t.slab(cu+nu*0.6,cv+nv*0.6,1.8 if nu else 3.9,3.9 if nu else 1.8,11.65,mat="trim",thick=0.28)
oriel(16.45,-6.5,1,0);oriel(16.45,6.5,1,0);oriel(-11,12.75,0,1);oriel(11,12.75,0,1)
t.box(16.75,0,1.2,5.3,0.65,3.6,"trim");t.panel(17.12,0,1,0,1.2,4.55,w=2.1,arch=True,mat="door")
for fl in range(4):
 h0=1.95+fl*3.35
 for y in (-10,-3.2,3.2,10):t.panel(16.45,y,1,0,h0,h0+2.25,w=1.25,arch=(fl==0))
 for x in (-13,-6.5,0,6.5,13):t.panel(x,12.75,0,1,h0,h0+2.25,w=1.25)
 for x in (-12,-6,0,6,12):t.panel(x,-12.75,0,-1,h0,h0+2.1,w=1.1)
finish(b,15.2,16.25,["Text Sec.7 + photos: Jacobethan brick oriels Tudor entry belt cornice stepped parapet"],["Letter C omitted; fire escape simplified out","Render1->2 iteration in README.md"],az=AZ,height_note="4st parapet 16.25m; Overture 20.1m likely includes neighbours/terrain")
