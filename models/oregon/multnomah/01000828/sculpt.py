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
 {'gersId':'18ced1e2-cec8-42f7-b59a-65fc9e5774ba','version':1,
  'outline':[[-122.646512,45.5367172],[-122.6465114,45.5365815],[-122.6464575,45.5365816],[-122.6464575,45.5366002],[-122.6463771,45.5366003],[-122.6463777,45.5367329],[-122.6464405,45.5367327],[-122.6464404,45.5367174],[-122.646512,45.5367172]]},
]
footprints.use(FOOTPRINTS, name='Nicolai--Cake--Olson House')
from _t10_helpers import *
from _oregon_finish import finish
REF='01000828'; AZ=180
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Nicolai-Cake-Olson 1905-06 Arts&Crafts 2.5st stucco over shingles 40x30ft,side gable low-pitched wide bracketed eaves,S asymmetrical 1st entrance porch W half Doric half-cols stucco piers shed roof,ribbon casements,2nd bays,W 1st bay shed roof,basement garage,photo S+W elevations
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.4, 0.37, 0.34),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.6; TOTAL=8.7; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.68,2.4,3.2,4)
bay_front(b,FRONT,2,EAVE,0.78,2.8)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): low-pitched side gable (TOTAL 9.4->8.7), entrance porch widened per S photo/Sec7
finish(b,EAVE,TOTAL,['Nicolai-Cake-Olson 1905-06 Arts&Crafts 2.5st stucco over shingles 40x30ft,side gable low-pitched wide bracketed eaves,S asymmetrical 1st entrance porch W half Doric half-cols stucco piers shed roof,ribbon casements,2nd bays,W 1st bay shed roof,basement garage,photo S+W elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
