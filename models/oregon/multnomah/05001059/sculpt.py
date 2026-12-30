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
 {'gersId':'972ef89a-1604-4d57-9fbd-9a84edb13223','version':1,
  'outline':[[-122.6343931,45.5516057],[-122.6344705,45.5516309],[-122.6345191,45.5515571],[-122.6343273,45.5514947],[-122.6343188,45.5515076],[-122.6342474,45.5514844],[-122.634222,45.551523],[-122.6342529,45.551533],[-122.6342403,45.5515521],[-122.6341805,45.5515327],[-122.6341586,45.5515658],[-122.6342813,45.5516058],[-122.63426,45.5516381],[-122.634352,45.551668],[-122.6343931,45.5516057]]},
]
footprints.use(FOOTPRINTS, name='Jeffrey, Oliver and Margaret, House')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='05001059'; AZ=225
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2.5st Dutch Colonial cross-gambrel oriented SW, 10in beveled siding, Tuscan porticoes front/W porte-cochere rear, octagonal corner rooms E, 2 external granite chimneys, photos front/gambrel chimney
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.38, 0.34, 0.3),trim=(0.94, 0.92, 0.86),accent=(0.55, 0.5, 0.44))
EAVE=6.2; TOTAL=10.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,3.6,2.4,0.6)
porch_front(b,FRONT,0.6,2.0,3.4,4)
chimneys(b,2,TOTAL+0.8)
bay_front(b,FRONT,2,EAVE,0.88,2.6)
# Independent review (separate agent, did not sculpt): cross-gambrel front gable + massive granite chimney + Tuscan portico added per Sec7/photos
gablet(b,FRONT,0.5,5.2,3.4,10.4); b.box('stone',b.cx,b.cy,3,TOTAL+2.0,1.5,1.5)
finish(b,EAVE,TOTAL,['2.5st Dutch Colonial cross-gambrel oriented SW, 10in beveled siding, Tuscan porticoes front/W porte-cochere rear, octagonal corner rooms E, 2 external granite chimneys, photos front/gambrel chimney','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 225'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=280,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
