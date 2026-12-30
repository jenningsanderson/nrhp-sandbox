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
 {'gersId':'d4d0e1b9-150c-4311-b27d-73af58e62e38','version':2,
  'outline':[[-123.0945973,44.5244795],[-123.0943522,44.5244733],[-123.0943497,44.5245248],[-123.0943872,44.5245258],[-123.0943834,44.5246011],[-123.0944329,44.5246024],[-123.0944322,44.5246158],[-123.0945193,44.524618],[-123.0945236,44.524532],[-123.0945946,44.5245338],[-123.0945973,44.5244795]]},
]
footprints.use(FOOTPRINTS, name='Stellmacher, Gus and Emma, Farmstead')
from _t10_helpers import *
from _oregon_finish import finish
REF='98001123'; AZ=90
# Bespoke manual sculpt tranche14 — nomination description read + photos viewed (substitute/text-only labelled where noted); form/features chosen for this building only.
# Farmstead house only modelled: Queen Anne 2st three-sided bay imbricated shingle gables balustrade, wrap porch turned posts spindle frieze shed roof pediment chamfered corner, faces E Tangent Loop, barn/outbuildings separate not in footprint, photos E/historic
# Iteration2 fix after render1 vs nomination photo: front-edge scoring (azimuth-weighted), pitched-roof rise steepened where fan roof read too shallow, feature/axis/colour corrections per README.md
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.48, 0.42, 0.34))
EAVE=6.4; TOTAL=11.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append(((_L-_d*0.5) if REF!='99001286' else -_d,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.9,2.6,3.3,7)
bay_front(b,FRONT,1,3.4,0.7,3.6)
dormers_front(b,FRONT,1,EAVE,TOTAL)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): three-sided parlor bay + wrap porch enlarged per Sec7/E facade
balconies_front(b,FRONT,2,3.4,2)
finish(b,EAVE,TOTAL,['Farmstead house only modelled: Queen Anne 2st three-sided bay imbricated shingle gables balustrade, wrap porch turned posts spindle frieze shed roof pediment chamfered corner, faces E Tangent Loop, barn/outbuildings separate not in footprint, photos E/historic','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch='footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation',az=55,height_note='Eave/total from nomination stories/form/photo checked vs Overture height; see evidence')
