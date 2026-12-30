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
 {'gersId':'58f4b80d-a6ec-4ab9-a82a-93269d0c5e87','version':3,
  'outline':[[-121.3164722,44.0565788],[-121.3167712,44.0563094],[-121.3166194,44.0562224],[-121.3164945,44.0563349],[-121.3160677,44.0560902],[-121.3161959,44.0559747],[-121.3160283,44.0558786],[-121.3157256,44.0561513],[-121.315793,44.05619],[-121.3158067,44.0561777],[-121.3159987,44.0562878],[-121.315976,44.0563082],[-121.3160322,44.0563405],[-121.3159962,44.0563729],[-121.3160631,44.0564114],[-121.3161174,44.0564425],[-121.3161533,44.0564103],[-121.3161885,44.0564304],[-121.3162111,44.0564101],[-121.3164007,44.0565188],[-121.3163878,44.0565304],[-121.3164722,44.0565788]]},
]
footprints.use(FOOTPRINTS, name='Bend High School')
from _t10_helpers import *
from _oregon_finish import finish
REF='93000916'; AZ=90
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 2st+high basement Beaux Arts brick/limestone school,U footprint 120x247ft,central tripartite arched portico,stone string courses/cornice balustrade parapet,photo front/side
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=10.5; TOTAL=11.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.8,w=1.5,arch=True,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,7.0,1.6,0.3)
band(b,9.8,10.5,'trim',0.14)
crests(b,FRONT,EAVE,7)
# Independent review (separate agent, did not sculpt): held confirmed (footprint fragment vs 120x247ft U/E plan); tripartite arched portico and balustrade parapet strengthened per front photo/Sec7
columns_front(b,FRONT,6,8.0,2.0,0.4)
crenellate(b,FRONT,EAVE,18)
band(b,0,2.2,'stone',0.14)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['2st+high basement Beaux Arts brick/limestone school,U footprint 120x247ft,central tripartite arched portico,stone string courses/cornice balustrade parapet,photo front/side','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform block misstates U massing',mismatch='HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform block misstates U massing',az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
