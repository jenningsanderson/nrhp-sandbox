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
 {'gersId':'32ce56fd-bc6d-41af-87a8-73d822a46a15','version':2,
  'outline':[[-123.1027272,44.0464682],[-123.1029636,44.0464687],[-123.1029639,44.0463998],[-123.1029795,44.0463998],[-123.1029796,44.0463568],[-123.1029629,44.0463567],[-123.1029635,44.0461132],[-123.1029805,44.0461132],[-123.1029806,44.0460701],[-123.1029683,44.0460701],[-123.1029685,44.0459982],[-123.1027636,44.0459981],[-123.1027636,44.0460069],[-123.1027076,44.0460069],[-123.1027077,44.0459902],[-123.1025754,44.0459901],[-123.1025753,44.0460079],[-123.1025126,44.0460078],[-123.1025126,44.0460021],[-123.102318,44.0460018],[-123.1023178,44.0460691],[-123.1022993,44.0460691],[-123.1022992,44.0461156],[-123.1023168,44.0461157],[-123.1023159,44.0463521],[-123.1023007,44.0463521],[-123.1023005,44.0463994],[-123.1023153,44.0463994],[-123.102315,44.0464667],[-123.1025523,44.0464672],[-123.1025523,44.0464766],[-123.1025999,44.0464767],[-123.1025998,44.046487],[-123.1026784,44.0464871],[-123.1026785,44.0464762],[-123.1027271,44.0464763],[-123.1027272,44.0464682]]},
]
footprints.use(FOOTPRINTS, name='Wilson, Woodrow, Junior High School')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='90001602'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1924 2st stucco/concrete junior high, square plan, flat roof, full entablature, rounded-pediment parapets, expansive windows between pilaster strips, arched N entry portico; photos viewed
b=B(REF,wall=(0.85, 0.82, 0.75),roof=(0.5, 0.48, 0.44),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.85, 0.82, 0.75)
EAVE=9; TOTAL=10.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,8.1,9.0,'trim',0.15)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.7,win_h=2.2)
pediment_front(b,FRONT,EAVE,10.2,0.30,0.6); crests(b,FRONT,EAVE,4)
# Independent review (separate agent, did not sculpt): arched N entry portico added (was pediment only), columns flanking
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,5.0,0.2,7.0)
columns_front(b,FRONT,4,7.0,2.0,0.34)
finish(b,EAVE,TOTAL,['1924 2st stucco/concrete junior high, square plan, flat roof, full entablature, rounded-pediment parapets, expansive windows between pilaster strips, arched N entry portico; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
