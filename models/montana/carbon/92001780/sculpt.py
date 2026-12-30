#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92001780 Benson, Dr. Theodore J., House, 10 N. Montana, Fromberg -- MANUAL bespoke.
# Evidence read/viewed 2026-12-28: Section 7 + photos (E front gambrel, S side,
# barn). 1.5-story Colonial Revival, clapboard 1907 first story, front-facing
# (east) gambrel 1912 shingle-clad ends, 3/4-length shed dormers both sides,
# full-length enclosed E porch low hip, two W rear additions (N hip, S flat),
# brick chimneys N+W, 1/1 windows. Barn W end lot = c2e946f3, not modeled.
# Match: 8c87cf36 18.3x9.6m E-W, contains 12 Montana Ave N (listed 10).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8c87cf36-1754-475a-b867-fa03db2f33bc','version':4,
  'outline':[[-108.9095111,45.3924088],[-108.9092833,45.3924141],[-108.9092869,45.3924912],[-108.9095147,45.3924859],[-108.9095111,45.3924088]]},
]
footprints.use(FOOTPRINTS, name='Benson, Dr. Theodore J., House')
from _big_horn_helpers import band, panels, win
REF='92001780'; GERS='8c87cf36-1754-475a-b867-fa03db2f33bc'
b=B(REF, wall=(0.90,0.88,0.82), roof=(0.32,0.28,0.24), trim=(0.96,0.95,0.92), accent=(0.38,0.30,0.24))
b.colors['glass']=(0.20,0.26,0.30); b.colors['stone']=(0.58,0.56,0.52); b.colors['door']=(0.30,0.22,0.16); b.colors['brick']=(0.55,0.30,0.22)
EAVE=3.05
b.walls(EAVE,mat='wall')
band(b,0,0.45,'stone',0.07)          # concrete foundation
band(b,2.82,3.02,'trim',0.09)        # molded frieze / floor division
# --- gambrel roof over main block x[-2.2,7.6], ridge E-W, profile in y-z
# footprint y[-3.6,5.5], centre y~0.95
prof=[(-3.85,EAVE),(-1.75,5.55),(0.95,7.05),(3.65,5.55),(5.75,EAVE)]  # S eave->break->ridge->break->N eave
x0,x1=-2.45,7.85
for (y_a,z_a),(y_b,z_b) in zip(prof,prof[1:]):
    b.quad('roof',[x0,z_a,-y_a],[x1,z_a,-y_a],[x1,z_b,-y_b],[x0,z_b,-y_b])
# gambrel end walls (shingle accent), east front + west
for x in (7.55,-2.15):
    pts=[(y,z) for y,z in [(-3.55,EAVE),(-1.75,5.55),(0.95,7.0),(3.65,5.55),(5.45,EAVE)]]
    cen=[x,4.6,-0.95]
    for (y_a,z_a),(y_b,z_b) in zip(pts,pts[1:]):
        b.tri('accent',cen,[x,z_a,-y_a],[x,z_b,-y_b])
    b.tri('accent',cen,[x,EAVE,-5.45],[x,EAVE,3.55])  # render2: close fan bottom (white hole in render1)
# --- enclosed east porch x[7.6,10.8]: low hip slab + front door/windows (photo1)
from _oregon_tranche1_helpers import hip_prism
hip_prism(b,9.2,0.95,3.4,9.3,3.05,3.85,over=0.25)  # render2: low hip porch, not slab
b.box('door',10.85,0.55,0.05,2.25,0.18,0.95)
for yy in (-2.45,-1.35,2.45,3.55):
    win(b,10.85,yy,1.05,2.25,w=0.95,yaw=math.pi/2)
b.box('stone',11.35,0.55,0,0.30,0.9,1.7)   # steps
# east gambrel windows x3 (photo1)
for yy in (-1.9,0.95,3.8):
    win(b,7.62,yy,3.85,5.15,w=0.85,yaw=math.pi/2)
# --- shed dormers both sides, 3/4 length
for sgn,yc in ((-1,-2.55),(1,4.45)):
    b.box('accent',2.6,yc,3.75,5.45,8.6,1.7)
    # shed roof slab sloping down outward
    y_out=yc+sgn*1.05; y_in=yc-sgn*1.05
    b.quad('roof',[-1.9,5.95,-y_in],[7.1,5.95,-y_in],[7.1,5.45,-y_out],[-1.9,5.45,-y_out])
    for xx in (0.2,2.6,5.0):  # INDEP JUDGE 3 dormer lights/side (photo5), was 4
        win(b,xx,yc+sgn*0.88,4.05,5.15,w=0.85)
# --- rear additions west x[-7.3,-2.2]: N hip + S flat (slabs at eave)
hip_prism(b,-4.75,3.1,5.2,4.7,3.05,3.95,over=0.2)  # N rear hip
b.box('roof',-4.75,-1.9,3.05,3.28,5.4,3.6)   # S flat porch
# side windows main + rear (panels on footprint edges: 0=S long,1=E,2=N long,3=W)
panels(b,0,5,0.95,2.45,w=0.9)   # south
panels(b,2,5,0.95,2.45,w=0.9)   # north
panels(b,3,2,0.95,2.45,w=0.9,door_at=0)  # west rear door+window
# chimneys brick N + W
b.box('brick',-1.9,5.62,0,5.25,0.42,0.42)  # INDEP JUDGE render4: chimneys were red towers dominating house (photo5 small stacks)
b.box('stone',-1.9,5.62,5.25,5.4,0.54,0.54)
b.box('brick',-7.45,0.95,0,4.95,0.46,0.46)  # W chimney abutting west wall, lower portion behind rear addition (text)
b.box('stone',-7.45,0.95,4.95,5.1,0.58,0.58)
finish(b,ROOT/f'models/montana/carbon/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/carbon/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
