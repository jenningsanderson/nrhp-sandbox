#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00001566 Methodist Episcopal Church, 116 Cedar St, Three Forks (1914) --
# MANUAL bespoke. Evidence: nomination Section 7 read + Photos pp.1,3,5,7
# viewed (1925 earthquake, pre-quake tower, current east front, south side).
# Brick one-storey rectangular Late Gothic Revival, raised concrete foundation,
# steeply pitched parapetted cross-gable roof asphalt shingles, large pointed-
# arch tracery windows gable ends N/E/S, massive Norman bell tower south side
# of east facade (main entrance, stepped parapet, corner buttresses lower
# two-thirds, shortened 20 ft after 1925 quake), basement 1/1 windows, belt
# course, sanctuary 32x32 ft. Match (latest Overture 2026-12-16.0): NRHP point
# ~210 m N of 116 E Cedar address point; queue candidates rejected (1st Ave
# houses with contained addresses, ML fragments). Reassigned to named
# "United Methodist Church" 5c42edec, class church/religious, 259.8 m2,
# 20.4x12.7 m, 8.6 m from 116 E Cedar point (point inside adjacent west annex
# 2b6609da, excluded). Assumptive flagged. ML height 5.0 rejected: eave 5.4,
# ridge 9.6, tower 11.2 by photo proportion + 30 ft sanctuary ceiling.
import sys
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _gallatin_churn_builder import B, finish, ROOT, PLANS
import footprints
FOOTPRINTS=[
 {'gersId':'5c42edec-3647-4b58-8ded-75f5b3261573','version':2,
  'outline':[[-111.5496274,45.8933088],[-111.54989,45.8933078],[-111.5498891,45.893205],[-111.549889,45.893193],[-111.5496265,45.893194],[-111.5496274,45.8933088]]},
]
footprints.use(FOOTPRINTS)
from _oregon_tranche1_helpers import panels, band, gable_prism
REF='00001566'; GERS=PLANS[REF][1]
b=B(REF, wall=(0.58,0.34,0.26), roof=(0.34,0.30,0.27), trim=(0.82,0.78,0.70), accent=(0.20,0.26,0.34))
b.colors['brick']=(0.58,0.34,0.26); b.colors['stone']=(0.72,0.69,0.62)
EAVE,RIDGE=5.4,9.6
# plan: x -8.1(west)..12.2(east front), y -5.3(south)..7.4(north)
b.walls(EAVE,mat='wall'); band(b,0,0.9,'stone',0.08); band(b,1.85,2.05,'brick',0.10)
# main ridge E-W + cross gable N-S at centre bay
gable_prism(b,2.0,1.05,20.3,12.7,EAVE,RIDGE,axis='x',over=0.3,gable_mat='wall')
gable_prism(b,2.0,1.05,9.5,12.7,EAVE,RIDGE-0.35,axis='y',over=0.3,gable_mat='wall')
# parapetted gable copings (trim strips at E/N/S gable peaks)
b.box('trim',12.25,1.05,RIDGE-0.25,RIDGE+0.12,0.35,1.6)
b.box('trim',2.0,7.45,RIDGE-0.6,RIDGE-0.23,1.6,0.35)
b.box('trim',2.0,-5.35,RIDGE-0.6,RIDGE-0.23,1.6,0.35)
# bell tower SE: square, stepped parapet, corner buttresses, entrance east
TX,TY=10.1,-3.1
b.box('wall',TX,TY,0,11.0,4.6,4.6)  # render1 fix: tower merged into roof mass
b.box('brick',TX,TY,11.0,11.35,5.0,5.0)
for dx,dy in ((2.15,2.15),(2.15,-2.15),(-2.15,-2.15)):
    b.box('wall',TX+dx,TY+dy,0,7.2,0.85,0.85)
    b.box('trim',TX+dx,TY+dy,7.2,7.55,1.0,1.0)
    b.box('wall',TX+dx,TY+dy,11.0,11.8,0.9,0.9)  # stepped parapet corners
# tower east: double doors under pointed arch + 3 small windows above
b.box('trim',12.48,TY,0.75,4.35,0.18,2.5); b.box('door',12.56,TY,0.85,3.55,0.18,2.05)
b.box('glass',12.56,TY,3.55,4.3,0.18,1.55)
for dy in (-1.25,0,1.25): b.box('glass',12.48,TY+dy,7.6,9.15,0.16,0.72)
# tower south: three stepping stair windows
for i,zz in enumerate((3.2,4.5,5.8)): b.box('glass',TX-1.3+i*1.3,-5.48,zz,zz+1.35,0.72,0.16)
# entry stairs east with guardwalls
for i in range(4): b.box('stone',13.05+i*0.42,TY,0,0.85-i*0.2,0.85,3.1)
b.box('brick',13.5,TY-1.85,0,1.35,2.4,0.35); b.box('brick',13.5,TY+1.85,0,1.35,2.4,0.35)
# large pointed-arch tracery windows: east gable (edge4 north part), N, S
def gothic_east(y):
    # independent judge fix: pointed-arch head (was rectangular dark slab)
    b.box('trim',12.3,y,2.35,6.55,0.16,3.1); b.box('glass',12.38,y,2.5,6.55,0.16,2.65)
    b.tri('trim',[12.34,6.4,-(y-1.55)],[12.34,6.4,-(y+1.55)],[12.34,7.95,-y])
    b.tri('glass',[12.42,6.45,-(y-1.32)],[12.42,6.45,-(y+1.32)],[12.42,7.75,-y])
    for dy in (-1.0,0,1.0): b.box('trim',12.46,y+dy,2.5,6.9,0.1,0.16)
    b.box('trim',12.46,y,4.55,4.8,0.1,3.05)
gothic_east(3.6)
def gothic_ns(x,y,sgn):
    b.box('trim',x,y+sgn*0.08,2.35,6.35,3.5,0.16); b.box('glass',x,y+sgn*0.16,2.5,6.3,3.05,0.16)
    yy=y+sgn*0.2; b.tri('trim',[x-1.75,6.2,-yy],[x+1.75,6.2,-yy],[x,7.7,-yy])
    yy=y+sgn*0.28; b.tri('glass',[x-1.52,6.25,-yy],[x+1.52,6.25,-yy],[x,7.5,-yy])
    for dx in (-1.0,0,1.0): b.box('trim',x+dx,y+sgn*0.24,2.5,6.6,0.16,0.1)
gothic_ns(2.0,7.4,1); gothic_ns(2.0,-5.35,-1)
# basement + flank windows N/S/E
panels(b,0,5,0.95,1.8,w=0.85); panels(b,3,5,0.95,1.8,w=0.85)
panels(b,0,2,3.1,4.7,w=0.8); panels(b,3,2,3.1,4.7,w=0.8)
panels(b,4,3,0.95,1.8,w=0.8)
panels(b,1,1,3.1,4.7,w=0.8)  # west rear single window
b.chimney(-6.2,-2.6,h=RIDGE+0.55)  # render1 fix: chimney floated off slope  # end-wall chimney south slope west
out=ROOT/'models/montana/gallatin/models-by-gers'/f'{GERS}.gltf'
finish(b,out)

# --- county-package candidate (2026-12-29 redo, 00001566 Methodist Episcopal Church): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/5c42edec-3647-4b58-8ded-75f5b3261573.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/5c42edec-3647-4b58-8ded-75f5b3261573.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
