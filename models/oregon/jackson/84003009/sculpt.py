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
 {'gersId':'f0081e71-361f-4b98-a63d-4da7ff8f6deb','version':3,
  'outline':[[-122.8745761,42.328308],[-122.8747942,42.3285389],[-122.8751028,42.3283796],[-122.8749901,42.3282603],[-122.8748502,42.3283325],[-122.8747448,42.3282209],[-122.8745761,42.328308]]},
]
footprints.use(FOOTPRINTS, name='Barnum Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='84003009'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 4st American Renaissance hotel,ivory glazed brick W/S,rusticated concrete 1st,plate glass,concrete flat-arch lintels keystones,stepped parapet flat roof,photo W/S
b=B(REF,wall=(0.85, 0.78, 0.62),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13.8; TOTAL=14.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,4,EAVE,spacing=3.8,w=1.3,arch=False,storefront=True,win_h=1.5)
band(b,3.5,3.9,'trim',0.12)
crests(b,FRONT,EAVE,6)
# Independent review (separate agent, did not sculpt): stepped parapet crests, rusticated ground-floor band and plate-glass storefront added per W/S photo/Sec7
crests(b,FRONT,EAVE,10)
band(b,0,3.5,'stone',0.16)
panels(b,FRONT,8,0.4,3.0,w=1.4,arch=True)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['4st American Renaissance hotel,ivory glazed brick W/S,rusticated concrete 1st,plate glass,concrete flat-arch lintels keystones,stepped parapet flat roof,photo W/S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
