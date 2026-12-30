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
 {'gersId':'a9de8276-07c0-4d43-8071-b90c8250a39c','version':2,
  'outline':[[-121.791403,42.217458],[-121.791398,42.217372],[-121.79128,42.217376],[-121.791283,42.217427],[-121.791326,42.217426],[-121.791329,42.217478],[-121.791246,42.21748],[-121.791248,42.217526],[-121.79127,42.217525],[-121.791273,42.217587],[-121.791426,42.217582],[-121.791424,42.217556],[-121.79147,42.217555],[-121.791468,42.217519],[-121.791531,42.217517],[-121.791528,42.217455],[-121.791403,42.217458]]},
]
footprints.use(FOOTPRINTS, name='Goeller, Fred, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='98000624'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# Queen Anne-Eastlake vertical clapboard gingerbread spindle fretwork, steep 12/12 roof 4 dormers 2 small gables octagonal turret, E front double-flue chimney, wrap porches balconies, photo E front
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.36, 0.32, 0.28),trim=(0.93, 0.9, 0.84),accent=(0.5, 0.42, 0.34))
EAVE=7.0; TOTAL=11.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,-1,3.9,10.4,3.9,mat='wall',octagon=True)
porch_front(b,FRONT,0.9,2.6,3.5,7)
balconies_front(b,FRONT,2,EAVE,3)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): octagonal turret moved/enlarged to front, wrap porch balconies emphasized per Sec7/E photo
finish(b,EAVE,TOTAL,['Queen Anne-Eastlake vertical clapboard gingerbread spindle fretwork, steep 12/12 roof 4 dormers 2 small gables octagonal turret, E front double-flue chimney, wrap porches balconies, photo E front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
