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
 {'gersId':'1070f3dd-950e-4171-aed2-61a3d3310951','version':1,
  'outline':[[-123.0401696,44.9414304],[-123.0405014,44.9415138],[-123.0405368,44.9414432],[-123.0405749,44.9413673],[-123.0406045,44.9413083],[-123.0404981,44.9412816],[-123.0402726,44.941225],[-123.0401696,44.9414304]]},
]
footprints.use(FOOTPRINTS, name='Bush and Brey Block and Annex')
from _t10_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import arch_front,gablet
REF='81000505'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# 2st Queen Anne brick 72x90ft+annex, E Commercial shops central recessed, paired/flat-arch windows, cast-iron belt cornice entablature patterned sloped parapet pediments central bays, awnings, photos corner/lithograph
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.6, 0.38, 0.32),roof=(0.34, 0.3, 0.28),trim=(0.86, 0.8, 0.7),accent=(0.42, 0.32, 0.26))
EAVE=8.6; TOTAL=9.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05,arch=False,storefront=True,win_h=1.5)
awning_front(b,FRONT,3.8,0.9,1.4)
pediment_front(b,FRONT,EAVE,TOTAL+0.4,0.2,0.5)
crests(b,FRONT,EAVE,7)
# Independent review (separate agent, did not sculpt): central pedimented round-arched portal + sloped parapet pediments added per Sec7/lithograph+photo
arch_front(b,FRONT,0.5,3.4,0.1,5.4); band(b,7.7,8.6,'trim',0.16)
finish(b,EAVE,TOTAL,['2st Queen Anne brick 72x90ft+annex, E Commercial shops central recessed, paired/flat-arch windows, cast-iron belt cornice entablature patterned sloped parapet pediments central bays, awnings, photos corner/lithograph','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
