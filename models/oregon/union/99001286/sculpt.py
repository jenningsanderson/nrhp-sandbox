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
 {'gersId':'a7b3f641-9b67-4a08-8569-456b7f498414','version':2,
  'outline':[[-117.9195985,45.0286564],[-117.9196714,45.0287225],[-117.9199078,45.0285924],[-117.9198349,45.0285263],[-117.9195985,45.0286564]]},
]
footprints.use(FOOTPRINTS, name='Hudelson, A.B. and Son, Building')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='99001286'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 1st stone 28x80ft wall13'11 ridge+8'4 front crest+3'2 total25'6, W front 1900 crest display windows stone arches rusticated imposts, photos W/S
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.76, 0.7, 0.6),roof=(0.42, 0.38, 0.34),trim=(0.88, 0.84, 0.76),accent=(0.5, 0.44, 0.36))
EAVE=4.3; TOTAL=9.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=5.0,w=1.05,arch=True,storefront=True,win_h=1.5)
pediment_front(b,FRONT,4.3,7.8,0.85,0.7)
crests(b,FRONT,6.2,5)
# Independent review (separate agent, did not sculpt): stone front crest/pediment enlarged to 25ft6 total, side arched openings sparse per Sec7/W photo
arch_front(b,FRONT,0.5,3.2,0.1,4.2)
finish(b,EAVE,TOTAL,["1st stone 28x80ft wall13'11 ridge+8'4 front crest+3'2 total25'6, W front 1900 crest display windows stone arches rusticated imposts, photos W/S",'Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
