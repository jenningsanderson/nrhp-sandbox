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
 {'gersId':'2473a59f-c9a2-4009-9285-ec56f80b9218','version':1,
  'outline':[[-122.6825357,45.5230518],[-122.6822558,45.5230568],[-122.6822754,45.5235961],[-122.6826268,45.5235898],[-122.6826208,45.5234253],[-122.6826202,45.5234101],[-122.6827238,45.5234082],[-122.6827216,45.5233483],[-122.6827464,45.5233479],[-122.6827453,45.5233178],[-122.6828349,45.5233162],[-122.6828315,45.5232213],[-122.6826506,45.5232246],[-122.6826446,45.523061],[-122.6825361,45.523063],[-122.6825357,45.5230518]]},
]
footprints.use(FOOTPRINTS, name='Weinhard Brewery Complex')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='00001018'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# Weinhard Brewery Complex 1906-07 red-brick Romanesque industrial complex in one footprint, varied multi-story masses, corbelled cornices, arched/12-1 sash openings, brew-house tower and tall chimney stacks; photos viewed
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.45, 0.42, 0.4),trim=(0.7, 0.6, 0.5),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=18; TOTAL=24; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,16.6,18,'trim',0.14)
openings(b,FRONT,5,EAVE,spacing=3.8,w=1.1,arch=True,win_h=1.7)
b.box('wall',b.cx+6,b.cy+4,EAVE,24,14,16)
prism(b,b.cx-9,b.cy+6,1.7,10,30,'brick',n=14); prism(b,b.cx-4,b.cy+9,1.2,10,26,'brick',n=12)
# Independent review (separate agent, did not sculpt): stepped brew-house mass + corbelled cornice band + chimney stacks strengthened (varied masses, not uniform block)
b.box('wall',b.cx-8,b.cy-8,EAVE,22,16,14)
band(b,14.2,15.2,'trim',0.16)
prism(b,b.cx+14,b.cy+16,1.6,18,30,'brick',n=12); prism(b,b.cx+19,b.cy+16,1.3,18,27,'brick',n=12)
finish(b,EAVE,TOTAL,['Weinhard Brewery Complex 1906-07 red-brick Romanesque industrial complex in one footprint, varied multi-story masses, corbelled cornices, arched/12-1 sash openings, brew-house tower and tall chimney stacks; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
