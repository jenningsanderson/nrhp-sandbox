#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000974 First Methodist Episcopal Church of Chester (Liberty Co Museum).
# Evidence: Section 7 + photos. White/dark lap siding gable-front east, square
# bell tower pyramidal cap on front gable, 5 windows/side shuttered, raised
# concrete basement, east double doors. Footprint 451c5ce3 16.6x8.9, east=edge3.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'451c5ce3-c95a-4d07-b360-aef9163d4d26','version':2,
  'outline':[[-110.9629821,48.5109822],[-110.9632067,48.5109697],[-110.9631966,48.5108899],[-110.962972,48.5109024],[-110.9629821,48.5109822]]},
]
footprints.use(FOOTPRINTS, name='First Episcopal Methodist Church of Chester')
from _big_horn_helpers import band,panels,win
REF='97000974'; GERS='451c5ce3-c95a-4d07-b360-aef9163d4d26'
b=B(REF,wall=(0.42,0.37,0.32),roof=(0.42,0.36,0.30),trim=(0.92,0.90,0.85),accent=(0.22,0.19,0.17))
b.colors['glass']=(0.55,0.58,0.55); b.colors['stone']=(0.72,0.70,0.66); b.colors['door']=(0.90,0.88,0.83); b.colors['brick']=(0.5,0.3,0.22)
EAVE=4.35; b.walls(EAVE); band(b,0,1.15,'stone',0.09)  # raised basement
b.gable_roof(EAVE,7.6)
for e in (0,2): panels(b,e,5,2.15,3.95,w=0.85)  # 5 shuttered windows/side
panels(b,0,4,0.35,1.0,w=0.75); panels(b,2,4,0.35,1.0,w=0.75)  # basement windows
# east front double doors + transom + steps (edge3 midpoint)
a,c=b.edges()[3]; ex,ey=(a[0]+c[0])/2,(a[1]+c[1])/2; yaw=math.atan2(c[1]-a[1],c[0]-a[0])
nn,L=b.outward(a,c)
win(b,ex+nn[0]*0.15,ey+nn[1]*0.15,1.2,3.35,w=1.7,yaw=yaw,mat='door')
win(b,ex+nn[0]*0.15,ey+nn[1]*0.15,3.45,3.95,w=1.7,yaw=yaw,mat='glass')
b.box('stone',ex+nn[0]*0.85,ey+nn[1]*0.85,0,1.15,1.1,2.3,yaw=yaw+math.pi/2)
# bell tower on front gable ridge east end + pyramidal cap
tx,ty=ex-nn[0]*1.7,ey-nn[1]*1.7
b.box('wall',tx,ty,6.6,8.55,1.65,1.65)
b.box('accent',tx,ty,7.35,8.25,1.78,1.78)
apex=[tx,9.85,-ty]
cs=[[tx-1.05,ty-1.05],[tx+1.05,ty-1.05],[tx+1.05,ty+1.05],[tx-1.05,ty+1.05]]
for i in range(4): b.tri('roof',b.P(cs[i],8.55),b.P(cs[(i+1)%4],8.55),apex)
finish(b,ROOT/f'models/montana/liberty/models-by-gers/{GERS}.gltf')
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/liberty/models-by-gers/{GERS}.gltf').read_bytes())
