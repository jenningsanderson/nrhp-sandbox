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
 {'gersId':'2bc6815a-5502-48e1-b079-80b0003e47c3','version':1,
  'outline':[[-123.9782915,45.486454],[-123.978268,45.4864679],[-123.9782653,45.4864894],[-123.9782851,45.4865059],[-123.9783158,45.4865077],[-123.9783393,45.4864938],[-123.978342,45.4864723],[-123.9783222,45.4864558],[-123.9782915,45.486454]]},
]
footprints.use(FOOTPRINTS, name='Cape Meares Lighthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='73002341'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# short conical/octagonal lighthouse tower with attached workroom,cast-iron gallery+balustrade,72-pane lantern,conical metal roof,photo tower+workroom; keeper dwellings separate not in footprint
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.15, 0.15, 0.16),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.2; TOTAL=12.4; FRONT=0  # lighthouse footprint edges <3m; front_edge inapplicable
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,1,EAVE,spacing=3.0,w=0.8,arch=False,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,2.1,0,9.2,'wall',n=16)
prism(b,b.cx,b.cy,1.45,9.2,11.0,'glass',n=12)
cone(b,b.cx,b.cy,1.75,11.0,12.4,'roof',n=12)
prism(b,b.cx,b.cy,2.35,8.9,9.25,'accent',n=16)
# Independent review (separate agent, did not sculpt): gallery/balustrade ring raised to lantern base and attached workroom gable added per S photo/Sec7
prism(b,b.cx,b.cy,2.45,8.85,9.3,'accent',n=16)
b.box('wall',b.cx+3.4,b.cy,0,3.0,3.6,3.2)
cone(b,b.cx+3.4,b.cy,2.2,3.0,4.6,'roof',n=4)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['short conical/octagonal lighthouse tower with attached workroom,cast-iron gallery+balustrade,72-pane lantern,conical metal roof,photo tower+workroom; keeper dwellings separate not in footprint','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
