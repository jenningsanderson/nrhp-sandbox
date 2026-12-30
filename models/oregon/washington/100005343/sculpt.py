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
 {'gersId':'4234be86-5131-49bf-aa92-82edc756ec02','version':1,
  'outline':[[-122.7667353,45.4565384],[-122.7666724,45.456562],[-122.7667368,45.4566465],[-122.766795,45.4566247],[-122.7669069,45.4565827],[-122.7668552,45.4565148],[-122.7667479,45.456555],[-122.7667353,45.4565384]]},
]
footprints.use(FOOTPRINTS, name='Fogelbo House')
from _t10_helpers import *
from _oregon_finish import finish
REF='100005343'; AZ=152
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# SUBSTITUTE SHPO nomination copy (NPS PDFs not digitized):1.5st Rustic peeled horizontal log,stone foundation+chimney,thick cedar-shingle roof long rafters,slider/casement,shutters,deck;photo in substitute nomination
b=B(REF,wall=(0.45, 0.34, 0.24),roof=(0.38, 0.3, 0.22),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.6; TOTAL=6.5; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.9,2.4,2.8,5)
chimneys(b,1,TOTAL,mat='stone')
band(b,0,0.7,'stone',0.12)
# Independent review (separate agent, did not sculpt): substitute: wider deck porch, stone chimney taller, log-wall banding
band(b,1.6,1.75,'accent',0.06)
band(b,2.7,2.85,'accent',0.06)
finish(b,EAVE,TOTAL,['SUBSTITUTE SHPO nomination copy (NPS PDFs not digitized):1.5st Rustic peeled horizontal log,stone foundation+chimney,thick cedar-shingle roof long rafters,slider/casement,shutters,deck;photo in substitute nomination','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 152'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'SUBSTITUTE: NPS Text/Photos PDFs not digitized (stub); Oregon SHPO nomination copy used and labelled'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
