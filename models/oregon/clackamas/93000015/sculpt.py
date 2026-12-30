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
 {'gersId':'7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c','version':2,
  'outline':[[-122.6501982,45.4520123],[-122.6503119,45.4520061],[-122.6503157,45.4520409],[-122.6502927,45.4520422],[-122.6502965,45.4520773],[-122.6503228,45.4520759],[-122.6503281,45.452124],[-122.6503877,45.4521208],[-122.6503898,45.4521394],[-122.6504991,45.4521334],[-122.6504978,45.4521215],[-122.6506126,45.4521152],[-122.6506056,45.4520512],[-122.6505788,45.4520527],[-122.6505763,45.45203],[-122.6505631,45.4520307],[-122.6505578,45.4519823],[-122.6504974,45.4519856],[-122.6505017,45.4520253],[-122.6504414,45.4520286],[-122.6504408,45.4520235],[-122.6504256,45.4520243],[-122.6504141,45.4519206],[-122.6503954,45.4519216],[-122.6503901,45.4518733],[-122.6503625,45.4518748],[-122.6503568,45.4518237],[-122.6502472,45.4518297],[-122.6502487,45.451844],[-122.6502128,45.451846],[-122.6502176,45.4518895],[-122.6502329,45.4518887],[-122.6502352,45.4519092],[-122.6501875,45.4519118],[-122.6501886,45.4519221],[-122.650138,45.4519248],[-122.6501373,45.4519183],[-122.6500294,45.4519242],[-122.6500379,45.4520008],[-122.650196,45.4519921],[-122.6501982,45.4520123]]},
]
footprints.use(FOOTPRINTS, name='Francis, Clarence E., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='93000015'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Tudor dark-red clinker brick, half-timbered stucco upper, many-gabled steep shake roof, leaded casements, U-plan, cast-stone doorway recessed porch, photos garden elevations; footprint 690m2 includes wings
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.42, 0.24, 0.2),roof=(0.4, 0.34, 0.28),trim=(0.88, 0.84, 0.76),accent=(0.3, 0.26, 0.22))
EAVE=4.7; TOTAL=9.9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.3,1.8,3.0,2)
chimneys(b,2,TOTAL)
dormers_front(b,FRONT,3,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): 1.5st Tudor massing lowered (EAVE 6.4->4.7, TOTAL 12.3->9.9) per Sec7/photo; many-gabled dormers added
band(b,3.1,3.35,'trim',0.14)
finish(b,EAVE,TOTAL,['2st Tudor dark-red clinker brick, half-timbered stucco upper, many-gabled steep shake roof, leaded casements, U-plan, cast-stone doorway recessed porch, photos garden elevations; footprint 690m2 includes wings','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
