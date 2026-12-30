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
 {'gersId':'399ba829-970f-47b2-8bda-4a62e2c1de4d','version':3,
  'outline':[[-123.0550417,42.434457],[-123.0550706,42.4344605],[-123.0549758,42.434766],[-123.0554176,42.434836],[-123.0554361,42.4347652],[-123.0553991,42.4347524],[-123.0554315,42.4346406],[-123.0553447,42.4346252],[-123.0553794,42.4344741],[-123.0554153,42.4344792],[-123.0554037,42.4344963],[-123.0555529,42.4345219],[-123.0555795,42.4344536],[-123.0556778,42.4344699],[-123.0556894,42.4344186],[-123.0556177,42.4344067],[-123.0556408,42.4343282],[-123.0552892,42.4342684],[-123.0552649,42.4343469],[-123.0551747,42.4343025],[-123.0551955,42.4342863],[-123.0552094,42.4342411],[-123.054926,42.4342104],[-123.0549179,42.434236],[-123.0548971,42.4342334],[-123.0548289,42.4342966],[-123.0548671,42.4343196],[-123.0548381,42.4344092],[-123.0549434,42.4344331],[-123.0549226,42.4344809],[-123.0545895,42.4344289],[-123.0545421,42.4345723],[-123.0547468,42.4346133],[-123.0547155,42.4347217],[-123.0548277,42.4347328],[-123.0548728,42.4345689],[-123.0549515,42.43458],[-123.0549931,42.4345023],[-123.0550417,42.434457]]},
]
footprints.use(FOOTPRINTS, name='Gold Hill High School')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000046'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 3st Beaux Arts brick+stucco on high concrete basement L-plan 93x92ft,boxed Colonial front portico,tall classroom windows,photo S front
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.78, 0.72, 0.6))
EAVE=11.5; TOTAL=12.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,4,7.5,2.2,0.34);pediment_front(b,FRONT,11.5,13.6,0.46,2.0);band(b,0,2.6,'stone',0.1)
# Independent review (tranche13, separate agent, did not sculpt): held confirmed (footprint merges gym/bus barn); high white basement band and wider boxed portico pediment per S photo
band(b,0,2.6,'trim',0.12)
finish(b,EAVE,TOTAL,['3st Beaux Arts brick+stucco on high concrete basement L-plan 93x92ft,boxed Colonial front portico,tall classroom windows,photo S front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex',mismatch='HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex',az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
