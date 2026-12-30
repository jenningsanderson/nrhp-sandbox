#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 76001121 Grand Union Hotel, 14th & Front Fort Benton -- MANUAL. Text+photo:
# 3-story solid red brick 115x85ft, cream brick trim/keystones, tall windows
# flattened curved heads, Renaissance Revival/eclectic, bold brick cornice/
# parapet, ground-floor commercial windows + corner entry, chimneys removed
# 1960s (not modeled). Photo3 in PDF is Chouteau Co Jail misfiled, ignored.
# Match reassigned bedbec01 named 'Grand Union Hotel' OSM, 698m2, 3 floors,
# contains Grand Union Hotel place 1 Grand Union Square; NRHP pt 220m SW,
# nearest fdca14e1/c4be7901 River St buildings rejected.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bedbec01-530a-4be8-9898-bee07934b3cd','version':7,
  'outline':[[-110.6681398,47.816346],[-110.668164,47.8163247],[-110.6682402,47.8163637],[-110.6682658,47.8163584],[-110.6682912,47.8163541],[-110.6682966,47.8163494],[-110.6683777,47.8162787],[-110.6684494,47.8162158],[-110.668339,47.8161593],[-110.6682894,47.8161339],[-110.6683261,47.8161017],[-110.6683435,47.8160865],[-110.6683659,47.8160664],[-110.6683447,47.8160556],[-110.6683177,47.8160418],[-110.6682963,47.8160306],[-110.6682801,47.8160225],[-110.6682523,47.8160077],[-110.6681882,47.8160641],[-110.668217,47.8160783],[-110.6682035,47.8160897],[-110.6681751,47.8160755],[-110.6681246,47.8161199],[-110.6681079,47.8161114],[-110.668093,47.8161245],[-110.6681106,47.8161335],[-110.6680946,47.8161477],[-110.667993,47.8162373],[-110.6680369,47.8162597],[-110.6680836,47.8162836],[-110.6680595,47.8163049],[-110.6681398,47.816346]]},
]
footprints.use(FOOTPRINTS, name='Grand Union Hotel')
from _big_horn_helpers import band,panels
REF='76001121'; GERS='bedbec01-530a-4be8-9898-bee07934b3cd'
b=B(REF,wall=(0.56,0.30,0.22),roof=(0.32,0.30,0.28),trim=(0.88,0.80,0.66),accent=(0.48,0.24,0.18))
b.colors['stone']=(0.60,0.56,0.50); b.colors['door']=(0.25,0.18,0.12)
EAVE=12.4
b.walls(EAVE); band(b,0,0.6,'stone',0.10)
band(b,4.15,4.45,'trim',0.13); band(b,8.25,8.55,'trim',0.13)   # string courses
band(b,11.7,12.4,'accent',0.22)                                 # bold cornice/parapet
b.flat_roof(EAVE)
# openings on long edges, 3 floors, arched upper
for idx in range(len(b.edges())):
    a,c=b.edges()[idx]; L=math.hypot(c[0]-a[0],c[1]-a[1])
    if L<3.0: continue
    cnt=max(2,int(L//2.6))
    panels(b,idx,cnt,0.9,3.7,w=1.15)
    panels(b,idx,cnt,5.0,7.9,w=1.0)
    panels(b,idx,cnt,9.1,11.5,w=1.0)
finish(b,ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
