#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80002404 Chouteau County Courthouse, 1308 Franklin St Fort Benton -- MANUAL bespoke, Tier C tranche5.
# Evidence 2026-12-28: nomination text + photos (front/north-side/1884 gable/clock-tower detail).
# 2.5-story soft local brick, cut granite trim, Queen Anne, large square tower left front
# corner (clock never inserted, decorated stone pilasters, painted metal roof/dome),
# three large gabled bays front+two sides, modified hip roof flat top, 62x88ft,
# daylight basement, 1st-floor straight stone lintels, 2nd arched stone lintels,
# 2-story brick rear addition hip roof, rear wall no openings.
# Match REASSIGNED named 0e8a2d76 'Chouteau County Courthouse' 441m W of NRHP point
# (point offset E toward river; nearest Front St candidates rejected named other
# buildings/chamber claimed). 1308 Franklin places (Clerk/MSU Extension) at building.
# Polygon 695m2 rotated grid, main+rear addition merged; assumptive flagged.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0e8a2d76-b328-45ff-8aa0-5c389cf099c1','version':7,
  'outline':[[-110.6714321,47.8175151],[-110.6714142,47.8175065],[-110.6714076,47.8175127],[-110.6713964,47.8175231],[-110.671386,47.8175328],[-110.6713716,47.8175463],[-110.6713893,47.8175548],[-110.6713786,47.8175648],[-110.6713885,47.8175695],[-110.6713814,47.8175762],[-110.6713913,47.817581],[-110.6713745,47.8175967],[-110.6714143,47.8176159],[-110.6713972,47.8176319],[-110.6716067,47.8177331],[-110.6715834,47.817755],[-110.6716782,47.8178008],[-110.6716855,47.817794],[-110.6717324,47.8178167],[-110.6718779,47.8176808],[-110.671781,47.817634],[-110.6717965,47.8176196],[-110.6717511,47.8175977],[-110.6715425,47.8174969],[-110.6715277,47.8175107],[-110.6714878,47.8174915],[-110.6714699,47.8175081],[-110.6714599,47.8175033],[-110.6714527,47.8175101],[-110.6714427,47.8175052],[-110.6714321,47.8175151]]},
]
footprints.use(FOOTPRINTS, name='Chouteau County Courthouse')
from _big_horn_helpers import band, panels, win
REF='80002404'; GERS='0e8a2d76-b328-45ff-8aa0-5c389cf099c1'
b=B(REF, wall=(0.52,0.30,0.24), roof=(0.23,0.26,0.30), trim=(0.80,0.76,0.68), accent=(0.66,0.58,0.48))
b.colors['glass']=(0.18,0.24,0.30); b.colors['door']=(0.25,0.18,0.13); b.colors['stone']=(0.62,0.58,0.50)
EAVE=9.4
b.walls(EAVE,mat='wall')
band(b,0,1.0,'stone',0.06)          # daylight basement granite
band(b,3.55,3.75,'trim',0.07)       # string courses
band(b,6.9,7.1,'trim',0.07)
band(b,9.05,EAVE,'trim',0.16)       # cornice
b.gable_roof(EAVE,13.1,hip=True)  # JUDGE r1: roof slab too flat/long, ridge raised    # modified hip, flat-ish top via hip ridge
# NE long side (edge13) + SW long side (edge22): straight-lintel 1st, arched 2nd
for e in (13,22):
    panels(b,e,6,1.25,3.3,w=1.05)
    b.face_openings(e,6,4.35,7.55,w=1.05,arch=True)
    panels(b,e,6,7.55,8.85,w=0.8)   # half-story small windows
# gabled bays: triangular pediments proud of NE/SW long sides at midpoints
for (mx,my,nx,ny) in [(-0.7,11.0,0.81,0.58),(-10.2,-4.8,-0.81,-0.58)]:
    dx,dy=-ny,nx
    a=[mx-dx*3.4+nx*0.25,EAVE, -(my-dy*3.4+ny*0.25)]
    c=[mx+dx*3.4+nx*0.25,EAVE, -(my+dy*3.4+ny*0.25)]
    apex=[mx+nx*0.25,12.1,-(my+ny*0.25)]
    b.tri('wall',a,c,apex); b.tri('trim',a,apex,[mx+nx*0.4,10.2,-(my+ny*0.4)])
# clock tower, SE front corner: square tower, stone pilaster bands, domed metal cap + finial
tx,ty=3.2,-5.2  # JUDGE r1: tower buried/small, moved to SE front corner + enlarged
b.box('wall',tx,ty,0,15.4,6.4,6.4,yaw=math.radians(-36))
for h in (3.55,6.9,10.6,14.6): b.box('trim',tx,ty,h,h+0.35,6.75,6.75,yaw=math.radians(-36))
win(b,tx+2.4,ty-2.4,11.6,14.2,w=1.3,yaw=math.radians(-36))   # arched tower opening (blank clock stage)
win(b,tx+2.4,ty-2.4,4.4,7.4,w=1.5,yaw=math.radians(-36))     # large front window over entry
b.box('door',tx+2.55,ty-2.55,0.05,3.1,1.5,0.25,yaw=math.radians(-36))
apex=[tx,19.0,-ty]
cs=[[tx-3.5,ty-3.5],[tx+3.5,ty-3.5],[tx+3.5,ty+3.5],[tx-3.5,ty+3.5]]
# rotate dome base -36deg to match tower
cs2=[]
for x,y in cs:
    dx,dy=x-tx,y-ty; th=math.radians(-36)
    cs2.append([tx+dx*math.cos(th)-dy*math.sin(th),ty+dx*math.sin(th)+dy*math.cos(th)])
for i in range(4): b.tri('roof',b.P(cs2[i],15.4),b.P(cs2[(i+1)%4],15.4),apex)
b.box('trim',tx,ty,18.8,19.8,0.22,0.22)  # finial/weathervane stem
b.chimney(-6,8,h=13.2)
finish(b,ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
