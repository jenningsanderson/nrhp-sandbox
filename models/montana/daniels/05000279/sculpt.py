#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05000279 LaPierre Barn, Tande Ranch Rd Scobey -- MANUAL bespoke HELD, Tier C tranche5.
# Evidence 2026-12-28: nomination text + photos S/E-N/N-W viewed. Massive gambrel
# banked barn 54x84ft ridge 30ft, 1910 main + 1916 L addition E shed/N hip, steeple
# cross-gabled louvered cupola center ridge, wood shingles, small 4-light windows,
# E/W loft dormer doors + ramps, S three bays (gambrel bay wide opening, center small
# gabled extension pedestrian door+louver vent, E addition wide opening), N sliding
# door/open passage/transoms, concrete foundation exposed N/NE.
# Match candidate d9896f9f ML rectangle 9.3x30.8m/285m2 containing 140 Tande Ln,
# 97m SW of NRHP point (place 'LaPierre Barn' 45m E): length fits 84ft axis but
# width 9.3m vs 54ft/16.5m = longitudinal ML split/partial. Sculpted for judge;
# footprint-fit <2.5 => HELD, not publishable, pending footprint redraw/rematch.
# 6ad7f5c6/2e2035c2 fragments rejected ancillary/split pieces.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d9896f9f-1d0f-466f-9b9b-d04f15424dba','version':4,
  'outline':[[-105.4795097,48.8440872],[-105.4795075,48.8438101],[-105.4793814,48.8438105],[-105.4793836,48.8440876],[-105.4795097,48.8440872]]},
]
footprints.use(FOOTPRINTS, name='LaPierre Barn')
from _big_horn_helpers import band, panels, win
REF='05000279'; GERS='d9896f9f-1d0f-466f-9b9b-d04f15424dba'
b=B(REF, wall=(0.60,0.52,0.42), roof=(0.42,0.38,0.33), trim=(0.78,0.72,0.62), accent=(0.50,0.43,0.35))
b.colors['glass']=(0.20,0.22,0.24); b.colors['door']=(0.32,0.26,0.20); b.colors['stone']=(0.62,0.60,0.56)
# pts rectangle x -3.8..5.6 (w9.4), y -18.4..12.3 (l30.7); south edge2? order from builder
EAVE=3.9; RIDGE=8.7
b.walls(EAVE,mat='wall')
band(b,0,0.7,'stone',0.07)
# gambrel roof profile across x, ridge N-S
prof=[(-4.9,EAVE),(-3.4,6.7),(0.9,RIDGE),(5.0,6.7),(6.5,EAVE)]
y0,y1=-18.7,12.6
for i in range(len(prof)-1):
    (xa,za),(xb,zb)=prof[i],prof[i+1]
    b.quad('roof',[xa,za,-y0],[xb,zb,-y0],[xb,zb,-y1],[xa,za,-y1])
for y in (y0+0.3,y1-0.3):  # gambrel gable ends S/N (JUDGE r1: fan left holes, strip-triangulated)
    base=[(prof[0][0]+0.2,EAVE),(prof[-1][0]-0.2,EAVE)]
    poly=[base[0]]+[(x,z) for x,z in prof[1:-1]]+[base[1]]
    for i in range(1,len(poly)-1):
        b.tri('wall',[poly[0][0],poly[0][1],-y],[poly[i][0],poly[i][1],-y],[poly[i+1][0],poly[i+1][1],-y])
# cupola center ridge
b.box('wall',0.9,-3.0,8.3,10.5,2.0,2.0)  # JUDGE r1: cupola buried
apex=[0.9,11.7,3.0]
for i,(x,y) in enumerate([( -0.1,-4.0),(1.9,-4.0),(1.9,-2.0),(-0.1,-2.0)]):
    x2,y2=[(-0.1,-4.0),(1.9,-4.0),(1.9,-2.0),(-0.1,-2.0)][(i+1)%4]
    b.tri('roof',[x,10.1,-y],[x2,10.1,-y2],apex)
win(b,0.9,-4.05,8.7,9.7,w=0.8)
# south openings: wide bay door + loft windows; center gabled extension
b.box('door',-1.2,-18.55,0.05,3.1,3.4,0.22)
b.box('door',3.6,-18.55,0.05,3.1,2.6,0.22)
for x,z in [(-2.6,5.2),(0.9,7.4),(4.2,5.2)]: win(b,x,-18.62,z,z+0.85,w=0.75)
b.box('wall',1.2,-19.6,0,2.9,2.6,2.2)
b.quad('roof',[-0.3,2.9,20.8],[1.2,3.9,20.8],[1.2,3.9,18.5],[-0.3,2.9,18.5])
b.quad('roof',[2.7,2.9,20.8],[1.2,3.9,20.8],[1.2,3.9,18.5],[2.7,2.9,18.5])
b.box('door',1.2,-20.78,0.05,2.3,0.95,0.18)
# east/west small windows + loft dormer doors
for y in range(-15,11,5):
    win(b,5.68,y,1.6,2.5,w=0.8,yaw=math.pi/2)
    win(b,-3.88,y,1.6,2.5,w=0.8,yaw=math.pi/2)
b.box('door',5.2,-3.0,4.6,6.6,0.5,2.6)   # east loft dormer door (in gambrel slope)
b.box('door',-3.4,-3.0,4.6,6.6,0.5,2.6)  # west loft dormer door
finish(b,ROOT/f'models/montana/daniels/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 05000279 LaPierre Barn): this bespoke
# script's legacy finish writes models/montana/daniels/models-by-gers/d9896f9f-1d0f-466f-9b9b-d04f15424dba.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/daniels/models-by-gers/d9896f9f-1d0f-466f-9b9b-d04f15424dba.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
