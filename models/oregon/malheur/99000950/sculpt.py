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
 {'gersId':'8f8756a5-8f81-486c-9bd8-4bd1ad015ced','version':2,
  'outline':[[-116.9621747,44.0236086],[-116.9621545,44.0236778],[-116.9621221,44.0236922],[-116.9621131,44.02373],[-116.9621341,44.0237472],[-116.962114,44.0238159],[-116.9621602,44.0238229],[-116.9621606,44.0238215],[-116.9622733,44.0238378],[-116.962353,44.0235514],[-116.9622169,44.0235318],[-116.9621947,44.0236117],[-116.9621747,44.0236086]]},
]
footprints.use(FOOTPRINTS, name='Oregon Short Line Railroad Depot')
from _t10_helpers import *
from _oregon_finish import finish
REF='99000950'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1.5-2st concrete-block-as-stone depot 98x36ft,red brick trim,Richardsonian/Craftsman,flared hip roof wide bracketed eaves,7 dormers,arched W entry,E pentagonal track bay,photo W/E/end
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.0; TOTAL=8.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.1,arch=True,storefront=False,win_h=1.5)
dormers_front(b,FRONT,7,EAVE,TOTAL)
porch_front(b,FRONT,0.55,2.4,3.2,4)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): dormers increased 3->7 and wide bracketed eave band + track-side bay added per W/E photos/Sec7
band(b,4.65,5.05,'trim',0.38)
bay_front(b,FRONT,1,EAVE,0.86,3.0)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1.5-2st concrete-block-as-stone depot 98x36ft,red brick trim,Richardsonian/Craftsman,flared hip roof wide bracketed eaves,7 dormers,arched W entry,E pentagonal track bay,photo W/E/end','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
