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
 {'gersId':'88d09929-3d19-4612-9d88-1cf90db045fb','version':1,
  'outline':[[-123.0935291,44.0540842],[-123.0935308,44.0538543],[-123.0933405,44.0538536],[-123.0933408,44.0538094],[-123.0930196,44.0538082],[-123.0930183,44.0539837],[-123.0930171,44.0541578],[-123.0933417,44.054159],[-123.0933423,44.0540835],[-123.0934133,44.0540838],[-123.0934502,44.0540839],[-123.0934794,44.054084],[-123.0935116,44.0540841],[-123.0935291,44.0540842]]},
]
footprints.use(FOOTPRINTS, name='US Post Office')
from _t10_helpers import *
from _oregon_finish import finish
REF='85001805'; AZ=90
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Eugene Post Office 2st flat roof RC,terra-cotta central section 7 bays fluted pilasters,molded spandrels,buff brick wings,granite entry stairs buttresses bronze torches,E front,photo front facade
b=B(REF,wall=(0.84, 0.78, 0.66),roof=(0.45, 0.43, 0.4),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=9.6; TOTAL=10.3; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.8,w=1.05,arch=False,storefront=False,win_h=2.4)
columns_front(b,FRONT,8,9.2,0.8,1.45)
band(b,8.9,9.65,'trim',0.16)
b.box('trim',b.cx-8,b.cy+6,10.3,12.2,4,4)
# Independent review (separate agent, did not sculpt): pilaster portico widened toward 7-bay terra-cotta center, entry steps band
band(b,0,0.9,'stone',0.22)
finish(b,EAVE,TOTAL,['Eugene Post Office 2st flat roof RC,terra-cotta central section 7 bays fluted pilasters,molded spandrels,buff brick wings,granite entry stairs buttresses bronze torches,E front,photo front facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=90,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
