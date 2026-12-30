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
 {'gersId':'4f9c4514-f938-4213-b1a6-007c1beb4ec5','version':2,
  'outline':[[-123.0284828,44.9395549],[-123.0288649,44.9396523],[-123.0289218,44.9395404],[-123.0289341,44.9395435],[-123.02902,44.9393746],[-123.0291094,44.9391988],[-123.0290968,44.9391956],[-123.0291546,44.939082],[-123.0287683,44.9389836],[-123.0287098,44.9390986],[-123.0285575,44.9390597],[-123.0283824,44.9394039],[-123.0285392,44.9394439],[-123.0284828,44.9395549]]},
]
footprints.use(FOOTPRINTS, name='Oregon State Capitol')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='88001055'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# Oregon State Capitol 1936-38 +1977 expansion in footprint: marble Stripped Classical block, flat roofs, tall narrow casements, N entrance/portico, central cylindrical drum with shallow dome and Oregon Pioneer statue; photos viewed
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.55, 0.55, 0.52),trim=(0.94, 0.92, 0.88),accent=(0.45, 0.38, 0.25))
b.colors['brick']=(0.88, 0.86, 0.8)
EAVE=16; TOTAL=51; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,14.6,15.6,'trim',0.14); band(b,0,1.2,'stone',0.12)
openings(b,FRONT,4,EAVE,spacing=3.0,w=1.1,win_h=2.2)
columns_front(b,FRONT,8,12,2.6,0.34)
b.box('wall',b.cx,b.cy+5,EAVE,18.5,27,27); b.box('wall',b.cx,b.cy+5,18.5,21.2,23,23); b.box('wall',b.cx,b.cy+5,21.2,24.4,19,19)
prism(b,b.cx,b.cy+5,8.0,24.4,37.5,'wall',n=20); prism(b,b.cx,b.cy+5,8.3,37.5,39.3,'trim',n=20)
dome(b,b.cx,b.cy+5,8.0,37.5,40.5,'trim',n=20)
b.box('stone',b.cx,b.cy+5,39.3,44,2.2,2.2); b.box('accent',b.cx,b.cy+5,44,51,0.9,0.9)
# Independent review (separate agent, did not sculpt): rotunda rebuilt per Sec7: four set-back pedestals, cylindrical drum 43ft to recessed parapet, pedestal+statue, TOTAL 31->51m (168ft to statue), marble not brown
finish(b,EAVE,TOTAL,['Oregon State Capitol 1936-38 +1977 expansion in footprint: marble Stripped Classical block, flat roofs, tall narrow casements, N entrance/portico, central cylindrical drum with shallow dome and Oregon Pioneer statue; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
