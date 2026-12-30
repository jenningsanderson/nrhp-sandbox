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
 {'gersId':'501f7bee-eb75-428f-bbe0-db27402e0847','version':1,
  'outline':[[-122.6846414,45.5313973],[-122.6847882,45.5313943],[-122.6847832,45.5312755],[-122.6847707,45.530981],[-122.6849061,45.5309782],[-122.685119,45.5309738],[-122.6851131,45.530835],[-122.6846213,45.5308435],[-122.6845709,45.5308445],[-122.6845912,45.5313983],[-122.6846414,45.5313973]]},
]
footprints.use(FOOTPRINTS, name='Portland Cordage Company Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='93000018'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# Industrial-Italianate red brick complex ~6 buildings varying heights full 200x200ft block,segmental windows,parapet gable ends,photo S/N factory elevations
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=10.5; TOTAL=12.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,3,EAVE,spacing=4.2,w=1.15,arch=True,storefront=False,win_h=1.5)
crests(b,FRONT,EAVE,7);band(b,3.4,3.65,'trim',0.09)
# Independent review (tranche13, separate agent, did not sculpt): held confirmed (~6 buildings merged); parapet gable pediment and segmental-arch factory windows added
pediment_front(b,FRONT,EAVE,TOTAL,0.42,0.6)
finish(b,EAVE,TOTAL,['Industrial-Italianate red brick complex ~6 buildings varying heights full 200x200ft block,segmental windows,parapet gable ends,photo S/N factory elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume misrepresents complex',mismatch='HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume misrepresents complex',az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
