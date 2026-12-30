#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003173 Fort Connah log building -- MANUAL bespoke.
# Evidence: Section 7 + photos 3-5. 24x16ft channeled log, 8ft walls, steep
# cedar shake gable, east central door flanked 2/2 windows, west 2 openings,
# no N/S openings, stone foundation, corner posts. Footprint f335be51 ML
# 8.6x6.0 oversize vs nominal - labelled. East front=edge3, west=edge1.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f335be51-a1d9-4cfd-a0c6-c22a6251e647','version':4,
  'outline':[[-114.0879488,47.4056261],[-114.0880238,47.4056453],[-114.0880647,47.4055723],[-114.0879896,47.4055531],[-114.0879488,47.4056261]]},
]
footprints.use(FOOTPRINTS, name='Fort Connah Site')
from _big_horn_helpers import band,panels
from _oregon_tranche1_helpers import gable_prism
REF='82003173'; GERS='f335be51-a1d9-4cfd-a0c6-c22a6251e647'
b=B(REF,wall=(0.40,0.29,0.19),roof=(0.45,0.38,0.30),trim=(0.52,0.40,0.27),accent=(0.34,0.24,0.16))
b.colors['glass']=(0.22,0.27,0.30); b.colors['stone']=(0.56,0.53,0.48); b.colors['door']=(0.26,0.18,0.11); b.colors['brick']=(0.5,0.3,0.22)
EAVE=2.45; b.walls(EAVE); band(b,0,0.35,'stone',0.10)
for h in (0.75,1.15,1.55,1.95): band(b,h,h+0.13,'accent',0.055)  # log courses
yaw=math.atan2(b.pts[2][1]-b.pts[1][1],b.pts[2][0]-b.pts[1][0])
gable_prism(b,-0.7,-0.6,9.2,6.6,EAVE,4.55,axis='x',over=0.4,yaw=yaw)  # render2: true gable, not fan pyramid
panels(b,3,3,0.95,1.95,w=0.85,door_at=1)  # east door flanked windows
panels(b,1,2,0.95,1.95,w=0.85)            # west openings
for x,y in b.pts: b.box('trim',x,y,0,2.6,0.34,0.34)  # vertical corner posts
finish(b,ROOT/f'models/montana/lake/models-by-gers/{GERS}.gltf')
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/lake/models-by-gers/{GERS}.gltf').read_bytes())
