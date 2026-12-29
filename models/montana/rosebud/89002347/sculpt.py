#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89002347 Cold Springs Ranch House, US 12 W Forsyth -- MANUAL bespoke, Tier C tranche5.
# Evidence 2026-12-28: nomination text + photos (SE/NE views) viewed. 1.5-story peeled
# hewn cottonwood log, saddle-notched 10 courses, hip roof asphalt shingles, single-bay
# hip dormers centered each roof end pair 9-light, stone foundation, 2 central brick
# chimneys, south primary facade inset porch full length (73ft veranda) 9 peeled log
# pillars + angle braces, NW inset rear porch enclosed vertical siding band 1/1 windows,
# NE hip-roofed 2-car garage clapboard + gabled breezeway (non-historic), 9/9 + 9-light
# casements, white trim, ~3000sqft main level.
# Match assumptive 3ba79cb5 L-polygon 62m E of NRHP point: main SW rectangle
# 24.4x17.3m + NE wing 12.2x12m = house+garage merged oversize (550m2); address
# 234 US12 in north outbuilding of same cluster, outbuildings N/W per text.
# West 70f3bb27 square + d9510fc9 rejected outbuildings. Model house on main
# rectangle, garage on NE wing, oversize labelled.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _tierc_t5_builder import B, finish, ROOT
from _big_horn_helpers import band, panels, win, gable_dormer
REF='89002347'; GERS='3ba79cb5-60d3-4407-80ba-536b6f6bae3f'
b=B(REF, wall=(0.45,0.34,0.24), roof=(0.32,0.29,0.26), trim=(0.88,0.86,0.80), accent=(0.60,0.50,0.38))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.30,0.20,0.12); b.colors['stone']=(0.58,0.55,0.50)
b.colors['brick']=(0.55,0.30,0.24); b.colors['clap']=(0.78,0.74,0.66)
# house = main SW rectangle of L polygon; garage = NE wing
b.pts=[[-16.3,-12.5],[8.1,-12.6],[8.2,4.8],[-16.3,4.8]]
b.cx=sum(p[0] for p in b.pts)/4; b.cy=sum(p[1] for p in b.pts)/4
EAVE=3.25
b.walls(EAVE,mat='wall')
band(b,0,0.45,'stone',0.07)
for h in (0.85,1.55,2.25,2.9): band(b,h,h+0.09,'accent',0.05)  # log courses
b.gable_roof(EAVE,6.05,hip=True,axis=[1,0])
gable_dormer(b,-14.6,-4.0,'W',2.6,3.5,4.9,depth=2.2,mat='wall',nwin=2)
gable_dormer(b,6.4,-4.0,'E',2.6,3.5,4.9,depth=2.2,mat='wall',nwin=2)
b.chimney(-7,0,h=7.0); b.chimney(1,0,h=7.0)
# south inset veranda: roof slab + 9 log pillars + floor
b.quad('roof',[-16.6,3.15,12.4],[8.5,3.15,12.4],[8.5,2.85,14.9],[-16.6,2.85,14.9])
b.quad('stone',[-16.3,0.14,12.5],[8.2,0.14,12.5],[8.2,0.14,14.8],[-16.3,0.14,14.8])
for k in range(9):
    x=-15.6+k*2.85; b.box('accent',x,-14.55,0,2.85,0.34,0.34)
panels(b,0,7,0.95,2.65,w=1.05,door_at=3)     # south facade behind veranda
panels(b,3,3,0.95,2.55,w=1.0)                # west end
# NW enclosed rear porch: pale siding + window band on north-west
b.box('clap',-11.0,5.15,0,2.7,10.0,0.9)
for k in range(5): win(b,-15.0+k*2.0,5.68,1.35,2.45,w=1.25)
panels(b,2,3,0.95,2.55,w=1.0)                # north windows east of porch
# NE garage wing (clapboard, hip-ish roof) + breezeway
b.box('clap',8.2,7.0,0,2.95,12.2,12.0)
b.box('roof',8.2,7.0,2.95,3.25,13.0,12.8)
b.box('roof',8.2,7.0,3.25,4.35,7.0,6.5)  # JUDGE r1: garage roof quad sprawled, replaced hip mass
b.box('door',14.42,7.0,0.05,2.45,0.18,4.6)   # garage door east
b.box('clap',6.0,2.2,0,2.6,4.4,3.2)          # breezeway link
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/rosebud/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=300)
