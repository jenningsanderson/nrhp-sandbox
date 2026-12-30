#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11000951 Modern Hotel, Whitehall -- MANUAL bespoke.
# Evidence: Section 7 + Text-PDF photos (Photos PDF not digitized). 2-story
# brick Western Commercial, flat roof corbelled parapet S+E, canted SE entry
# dogtooth, arched 1/1 windows triple rowlock, south storefronts awnings,
# east 5 upper windows, additions N/W in stepped footprint 1d73ca6e.
# South edges=1,3; east=edge4; north=edge5; west=edge0.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1d73ca6e-0436-431b-aee1-d4a6937914ff','version':4,
  'outline':[[-112.099909,45.870559],[-112.099924,45.870434],[-112.099629,45.870417],[-112.099638,45.870343],[-112.09947,45.870333],[-112.099446,45.870531],[-112.099909,45.870559]]},
]
footprints.use(FOOTPRINTS, name='Modern Hotel')
from _big_horn_helpers import band,panels,win
REF='11000951'; GERS='1d73ca6e-0436-431b-aee1-d4a6937914ff'
b=B(REF,wall=(0.54,0.34,0.25),roof=(0.34,0.32,0.30),trim=(0.66,0.46,0.34),accent=(0.42,0.26,0.19))
b.colors['glass']=(0.20,0.27,0.32); b.colors['stone']=(0.60,0.56,0.51); b.colors['door']=(0.26,0.20,0.15); b.colors['brick']=(0.54,0.34,0.25)
EAVE=7.3; b.walls(EAVE); band(b,0,0.5,'stone',0.08); b.flat_roof(EAVE)
band(b,3.7,3.92,'trim',0.11)
# arched upper windows south (4 on original east block edge3 + 3 west edge1), east 5
for e,cnt in [(3,4),(1,3),(4,5),(5,4),(0,2)]:
 b.face_openings(e,cnt,4.55,6.35,w=0.95,arch=True)
# south storefronts + awnings edges 3,1; east doors/windows edge4
panels(b,3,3,0.65,3.25,w=2.4,door_at=1)
panels(b,1,3,0.65,3.25,w=2.2,door_at=1)
panels(b,4,4,0.65,3.1,w=1.35,door_at=1)
for e in (3,1):
 a,c=b.edges()[e]; nn,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 mx,my=(a[0]+c[0])/2+nn[0]*0.85,(a[1]+c[1])/2+nn[1]*0.85
 b.box('accent',mx,my,3.3,3.48,L*0.82,1.7,yaw=yaw)  # corrugated metal awning slab
# canted SE entry corner feature at pts[5] area: diagonal door + arched window above
ex,ey=b.pts[5]
b.box('accent',ex-0.55,ey+0.55,0,7.3,2.3,0.5,yaw=math.pi/4)
win(b,ex-0.25,ey+0.25,0.05,2.65,w=1.15,yaw=math.pi/4,mat='door')
win(b,ex-0.25,ey+0.25,4.55,6.5,w=1.05,yaw=math.pi/4)
b.box('accent',ex+0.35,ey-0.35,2.85,3.05,2.0,1.1,yaw=math.pi/4)  # semicircular awning approx
for x,y in [(-10,6),(2,2),(12,-6)]: b.box('brick',x,y,EAVE,EAVE+1.1,0.7,0.7)
finish(b,ROOT/f'models/montana/jefferson/models-by-gers/{GERS}.gltf')
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/jefferson/models-by-gers/{GERS}.gltf').read_bytes())
