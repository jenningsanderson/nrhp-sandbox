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
 {'gersId':'e621d9b4-d1a2-40cb-813a-076024d725f9','version':1,
  'outline':[[-121.3105857,44.0598292],[-121.3108601,44.0598257],[-121.3109953,44.0596988],[-121.310825,44.059605],[-121.3105857,44.0598292]]},
]
footprints.use(FOOTPRINTS, name='New Taggart Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='88000087'; AZ=0
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 2st trapezoidal pink tuff hotel 63ft N frontage,segmental-arch sash,denticulated stone cornice,ground shop bays,flat asphalt roof,photo N facade
b=B(REF,wall=(0.78, 0.62, 0.52),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=7.6; TOTAL=8.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.1,arch=True,storefront=True,win_h=1.5)
band(b,7.2,7.6,'trim',0.12)
awning_front(b,FRONT,3.4,0.9,1.4)
# Independent review (separate agent, did not sculpt): denticulated stone cornice (12 crests) and ground shopfront glass band added per N facade photo/Sec7
crests(b,FRONT,EAVE,12)
panels(b,FRONT,8,0.35,2.9,w=1.4,arch=True)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['2st trapezoidal pink tuff hotel 63ft N frontage,segmental-arch sash,denticulated stone cornice,ground shop bays,flat asphalt roof,photo N facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
