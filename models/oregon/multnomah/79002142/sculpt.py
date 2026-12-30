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
 {'gersId':'64ecdd7f-fb33-4882-afe2-18559454939e','version':2,
  'outline':[[-122.677847,45.516497],[-122.6785757,45.516691],[-122.6788536,45.5161784],[-122.678125,45.5159844],[-122.6779874,45.5162381],[-122.677847,45.516497]]},
]
footprints.use(FOOTPRINTS, name='U.S. Courthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='79002142'; AZ=0
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 8st+basement/attic 160ft square doughnut 65x78ft light court,Wilkerson sandstone,N Main facade 11 bays rusticated base 24 granite steps,photo N entry
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.7),accent=(0.3, 0.28, 0.26))
EAVE=30.0; TOTAL=32.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,8,EAVE,spacing=4.6,w=1.4,arch=False,storefront=False,win_h=2.2)
columns_front(b,FRONT,6,8.5,2.6,0.62);band(b,6.4,7.0,'trim',0.12);band(b,25.5,26.2,'trim',0.12)
# Independent review (tranche13, separate agent, did not sculpt): held confirmed (3685m2 fills light court/grounds); windows enlarged, entry columns taller, rusticated base band
band(b,0,3.2,'stone',0.14)
finish(b,EAVE,TOTAL,['8st+basement/attic 160ft square doughnut 65x78ft light court,Wilkerson sandstone,N Main facade 11 bays rusticated base 24 granite steps,photo N entry','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon',mismatch='HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon',az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
