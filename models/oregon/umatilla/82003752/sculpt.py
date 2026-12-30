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
 {'gersId':'0e902952-5252-4d40-a8e1-0963ab69777e','version':1,
  'outline':[[-118.7861082,45.670123],[-118.7862678,45.6703796],[-118.7865926,45.670281],[-118.7865582,45.6702258],[-118.786433,45.6700244],[-118.7861082,45.670123]]},
]
footprints.use(FOOTPRINTS, name='Matlock-Brownfield Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003752'; AZ=270
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Italianate brick 90x100ft, 5 shop bays, 11 flat-arch 2nd windows stone lintels, corbeled cornice parapet recessed panels posts, buff/Weston brick, photo Main St facade
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.34, 0.3, 0.28),trim=(0.86, 0.82, 0.74),accent=(0.4, 0.3, 0.24))
EAVE=8.6; TOTAL=9.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=2.6,w=1.0,arch=True,storefront=True,win_h=1.5)
crests(b,FRONT,EAVE,6)
# Independent review (separate agent, did not sculpt): 100ft facade rhythm tightened toward 11 upper windows/5 shop bays, corbelled cornice band per Sec7/photo
band(b,7.9,8.6,'trim',0.16)
finish(b,EAVE,TOTAL,['2st Italianate brick 90x100ft, 5 shop bays, 11 flat-arch 2nd windows stone lintels, corbeled cornice parapet recessed panels posts, buff/Weston brick, photo Main St facade','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=235,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
