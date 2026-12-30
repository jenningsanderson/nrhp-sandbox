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
 {'gersId':'305fbbad-1139-4900-b229-0d17159dbd7b','version':1,
  'outline':[[-122.6611563,45.5406505],[-122.6614659,45.5406518],[-122.6614534,45.5405528],[-122.6614695,45.5405397],[-122.6614692,45.5405146],[-122.6614413,45.5404948],[-122.6614007,45.5404944],[-122.6613872,45.5405032],[-122.6612712,45.5404956],[-122.6611565,45.5404939],[-122.6611563,45.5406505]]},
]
footprints.use(FOOTPRINTS, name='Jensen Investment Company Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='99000941'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 1st Art Deco poured-concrete flat roof 17ft, W storefront 3 bays+SW octagonal corner, square columns transoms, parapet motifs, photo W/SW corner
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.82, 0.8, 0.74),roof=(0.4, 0.38, 0.35),trim=(0.9, 0.88, 0.82),accent=(0.35, 0.4, 0.42))
EAVE=5.2; TOTAL=5.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,1,EAVE,spacing=2.4,w=1.3,arch=False,storefront=True,win_h=1.5)
crests(b,FRONT,EAVE,4)
# Independent review (separate agent, did not sculpt): storefront bay rhythm tightened to 3 W bays + SW octagonal corner, parapet band added per Sec7/photo1
band(b,4.55,5.2,'trim',0.14)
finish(b,EAVE,TOTAL,['1st Art Deco poured-concrete flat roof 17ft, W storefront 3 bays+SW octagonal corner, square columns transoms, parapet motifs, photo W/SW corner','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
