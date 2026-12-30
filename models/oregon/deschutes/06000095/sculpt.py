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
 {'gersId':'65454865-2efb-41c8-86a9-549050f873b8','version':4,
  'outline':[[-121.5444372,44.2909549],[-121.5445739,44.290954],[-121.5445718,44.2907925],[-121.5442092,44.2907949],[-121.5442113,44.2909587],[-121.544348,44.2909578],[-121.5443484,44.290987],[-121.5444377,44.2909864],[-121.5444372,44.2909549]]},
]
footprints.use(FOOTPRINTS, name='Sisters High School')
from _t10_helpers import *
from _oregon_finish import finish
REF='06000095'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st Colonial Revival red-brick school,steep hip composition roof peak 31.5ft,boxed cornice wide frieze,sets of five 8/8 windows,pedimented former entrance S,photo exterior brick bays
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.8; TOTAL=9.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.2,w=1.5,arch=False,storefront=False,win_h=1.5)
pediment_front(b,FRONT,EAVE,7.0,0.30,0.8)
columns_front(b,FRONT,2,4.4,1.2,0.24)
# Independent review (separate agent, did not sculpt): boxed cornice/wide frieze band and grouped tall window band added; pedimented S entrance strengthened per Sec7 (peak 31.5ft)
band(b,4.1,4.8,'trim',0.18)
panels(b,FRONT,8,0.9,3.6,w=1.4,arch=True)
pediment_front(b,FRONT,EAVE,7.2,0.36,1.0)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st Colonial Revival red-brick school,steep hip composition roof peak 31.5ft,boxed cornice wide frieze,sets of five 8/8 windows,pedimented former entrance S,photo exterior brick bays','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
