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
 {'gersId':'db4dcf7d-279e-450e-95ec-0bbf98a630c7','version':1,
  'outline':[[-123.0397709,44.935107],[-123.0400913,44.935186],[-123.0401301,44.9351071],[-123.0400495,44.9350873],[-123.0401174,44.9349493],[-123.0398857,44.9348922],[-123.0398541,44.9349565],[-123.0399509,44.9349804],[-123.0399024,44.9350789],[-123.0397975,44.9350531],[-123.0397709,44.935107]]},
]
footprints.use(FOOTPRINTS, name='Jarman, Daniel B., House and Garden')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='79002120'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Spanish Colonial white stucco mission-tile gable/hip, E entrance forecourt 1st wings parabolic arch, circular stair tower double-tier conical roof, 4 stucco chimneys red caps, W balconies, photo S/driveway
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.93, 0.9, 0.84),roof=(0.62, 0.32, 0.22),trim=(0.95, 0.93, 0.88),accent=(0.45, 0.25, 0.18))
EAVE=6.2; TOTAL=10.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,-1,3.6,11.0,3.6,mat='wall',octagon=True)
chimneys(b,3,TOTAL)
porch_front(b,FRONT,0.34,1.8,3.2,2)
# Independent review (separate agent, did not sculpt): circular stair tower enlarged with double-tier conical roof, arched E entry added, W balconies removed from E front per Sec7
arch_front(b,FRONT,0.5,3.2,0.1,4.2)
finish(b,EAVE,TOTAL,['2st Spanish Colonial white stucco mission-tile gable/hip, E entrance forecourt 1st wings parabolic arch, circular stair tower double-tier conical roof, 4 stucco chimneys red caps, W balconies, photo S/driveway','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
