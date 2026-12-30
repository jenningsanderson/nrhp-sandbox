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
 {'gersId':'6edfeedf-a547-4fd1-9fdb-47de1873956b','version':4,
  'outline':[[-123.3944275,45.100522],[-123.3943605,45.1005236],[-123.3943584,45.1004782],[-123.3942217,45.1004813],[-123.3942254,45.1005608],[-123.3941826,45.1005618],[-123.3941864,45.100644],[-123.3942775,45.1006419],[-123.3942747,45.1005832],[-123.3944301,45.1005796],[-123.3944275,45.100522]]},
]
footprints.use(FOOTPRINTS, name='Travelers Home')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003757'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Italian Villa/Queen Anne shiplap low hipped roof boxed eaves,central facade gable patterned shingle sunburst,3-bay S facade central porch+upper deck door,rear 1st lean-to,photo S/W
b=B(REF,wall=(0.58, 0.52, 0.46),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=6.6; TOTAL=9.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.58,2.2,3.5,4);balconies_front(b,FRONT,2,EAVE,1)
# Independent review (tranche13, separate agent, did not sculpt): detached floating pediment triangle removed; central porch widened with upper balcony deck per S photo
band(b,EAVE-0.35,EAVE,'trim',0.12)
finish(b,EAVE,TOTAL,['2st Italian Villa/Queen Anne shiplap low hipped roof boxed eaves,central facade gable patterned shingle sunburst,3-bay S facade central porch+upper deck door,rear 1st lean-to,photo S/W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
