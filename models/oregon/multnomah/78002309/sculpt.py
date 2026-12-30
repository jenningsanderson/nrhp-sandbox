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
 {'gersId':'6ab1d897-fdb1-482e-b84d-4b3eea3b2828','version':1,
  'outline':[[-122.6964859,45.5130791],[-122.696434,45.5131703],[-122.6967098,45.5132478],[-122.6967453,45.5131855],[-122.696693,45.5131708],[-122.6967944,45.5129924],[-122.6965773,45.5129314],[-122.6965234,45.5130262],[-122.6965855,45.5130436],[-122.6965544,45.5130984],[-122.6964859,45.5130791]]},
]
footprints.use(FOOTPRINTS, name='Bowles, Joseph R., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='78002309'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st reinforced concrete Spanish tile roof Italian marble columns Sorrento villa,atrium reflecting pool,porte-cochere arcade,photo scale model N+atrium arch
b=B(REF,wall=(0.76, 0.68, 0.55),roof=(0.62, 0.35, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=7.4; TOTAL=10.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=1.5)
columns_front(b,FRONT,7,4.3,2.3,0.76);porch_front(b,FRONT,0.7,2.0,3.4,5)
# Independent review (tranche13, separate agent, did not sculpt): held confirmed (atrium court filled by footprint); arcade arched openings and taller marble columns added
band(b,EAVE-0.4,EAVE,'trim',0.13)
finish(b,EAVE,TOTAL,['2st reinforced concrete Spanish tile roof Italian marble columns Sorrento villa,atrium reflecting pool,porte-cochere arcade,photo scale model N+atrium arch','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings as one polygon; uniform hip volume fills court',mismatch='HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings as one polygon; uniform hip volume fills court',az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
