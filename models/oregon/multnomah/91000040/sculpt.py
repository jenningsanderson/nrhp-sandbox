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
 {'gersId':'564e37de-345a-4b74-b4aa-7aaed4a5b50b','version':1,
  'outline':[[-122.6393997,45.5269723],[-122.6396426,45.5272724],[-122.6398599,45.527186],[-122.6397512,45.5270517],[-122.6396687,45.5270845],[-122.6396525,45.5270645],[-122.6397154,45.5270395],[-122.6395966,45.5268929],[-122.6395335,45.5269179],[-122.6395117,45.526891],[-122.6397031,45.526815],[-122.6396091,45.5266988],[-122.6392829,45.5268284],[-122.6393825,45.5269515],[-122.6394431,45.5269274],[-122.63946,45.5269483],[-122.6393997,45.5269723]]},
]
footprints.use(FOOTPRINTS, name='Del Rey Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000040'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st L-plan Spanish Colonial stucco 30 units,clay tile pent roofs,arched openings wrought iron balconies,stepped parapets,photo S Glisan/Hoyt facades
b=B(REF,wall=(0.88, 0.82, 0.72),roof=(0.35, 0.3, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.62, 0.35, 0.26))
EAVE=7.0; TOTAL=8.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.8,w=1.2,arch=True,storefront=False,win_h=1.5)
balconies_front(b,FRONT,2,EAVE,4);crests(b,FRONT,EAVE,9);awning_front(b,FRONT,6.45,0.97,1.95)
# Independent review (tranche13, separate agent, did not sculpt): full tile flat roof corrected to dark built-up roof with deep clay-tile pent awning; stepped parapet crests and arched openings strengthened
band(b,EAVE-0.45,EAVE,'trim',0.13)
finish(b,EAVE,TOTAL,['2st L-plan Spanish Colonial stucco 30 units,clay tile pent roofs,arched openings wrought iron balconies,stepped parapets,photo S Glisan/Hoyt facades','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
