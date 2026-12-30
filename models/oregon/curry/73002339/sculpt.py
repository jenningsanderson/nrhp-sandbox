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
 {'gersId':'3f1f60d6-b2cb-45de-a7d5-1812270661a3','version':1,
  'outline':[[-124.563638,42.8370544],[-124.5636488,42.837059],[-124.5636608,42.8370611],[-124.563673,42.8370605],[-124.5636845,42.8370574],[-124.563695,42.8370514],[-124.5637025,42.8370432],[-124.5637061,42.8370334],[-124.5637051,42.8370231],[-124.5636986,42.8370135],[-124.5636929,42.837009],[-124.5636918,42.8369529],[-124.5636725,42.8369537],[-124.5636713,42.8369381],[-124.5636426,42.8369393],[-124.5636437,42.8369541],[-124.5636252,42.8369549],[-124.5636297,42.8370128],[-124.5636249,42.8370198],[-124.5636224,42.8370291],[-124.563624,42.8370388],[-124.5636294,42.8370475],[-124.563638,42.8370544]]},
]
footprints.use(FOOTPRINTS, name='Cape Blanco Lighthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='73002339'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 59ft conical white brick tower,attached 1st gabled workroom 15.5x23ft,S gabled entrance portico,segmental 4/4 windows,gallery+lantern,photo station+tower
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.15, 0.15, 0.16),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.6; TOTAL=18.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,5.4,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.0,w=0.9,arch=True,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy+3.6,2.9,0,15.2,'wall',n=18)
prism(b,b.cx,b.cy+3.6,1.7,15.2,17.2,'glass',n=12)
cone(b,b.cx,b.cy+3.6,2.0,17.2,18.6,'roof',n=12)
porch_front(b,FRONT,0.35,1.4,2.8,2)
# Independent review (separate agent, did not sculpt): gallery ring + lantern enlarged and tower beltcourse added per station photo/Sec7 (59ft tower)
prism(b,b.cx,b.cy+3.6,2.15,14.9,15.35,'accent',n=16)
prism(b,b.cx,b.cy+3.6,3.05,7.4,7.8,'trim',n=18)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['59ft conical white brick tower,attached 1st gabled workroom 15.5x23ft,S gabled entrance portico,segmental 4/4 windows,gallery+lantern,photo station+tower','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
