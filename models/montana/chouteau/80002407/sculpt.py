#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80002407 Fort Benton Engine House, Front & 15th -- MANUAL. Text+photos:
# 1.5-story local soft brick 22x60ft, jerkin-head gable metal roof, board
# gable ends, front (W long side) two double doors + centre gabled roof
# extension w/ small window, bell tower 5ft sq 11ft above ridge gabled top
# (absent in 1979 photos - modeled per text, flagged), two chimneys E side,
# rear 10x12ft flat-roof addition w/ parapets. Match reassigned a1dcaef5
# named Fort Benton Chamber Of Commerce (Old Engine House = Chamber Visitor
# Center, 1421 Front St); NRHP pt 437m E at bridge, ML squares rejected.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a1dcaef5-8ae3-480e-bd4e-98c1930a1e45','version':7,
  'outline':[[-110.6673324,47.8172867],[-110.6673381,47.8172813],[-110.6673519,47.8172691],[-110.6673992,47.8172266],[-110.6674073,47.8172193],[-110.6674099,47.8172169],[-110.6674089,47.8172164],[-110.6674007,47.8172123],[-110.6673653,47.8171946],[-110.6673208,47.8171722],[-110.6673101,47.8171819],[-110.6672918,47.8171983],[-110.6672628,47.8172244],[-110.6672355,47.817249],[-110.6672237,47.8172596],[-110.6671989,47.817282],[-110.667174,47.8173044],[-110.6672432,47.8173391],[-110.6672631,47.817349],[-110.6672725,47.8173406],[-110.6672869,47.8173276],[-110.6673128,47.8173042],[-110.6673324,47.8172867]]},
]
footprints.use(FOOTPRINTS, name='Fort Benton Engine House')
from _big_horn_helpers import band,panels,win
REF='80002407'; GERS='a1dcaef5-8ae3-480e-bd4e-98c1930a1e45'
b=B(REF,wall=(0.62,0.38,0.28),roof=(0.42,0.44,0.45),trim=(0.88,0.84,0.76),accent=(0.78,0.74,0.66))
b.colors['stone']=(0.58,0.55,0.50); b.colors['door']=(0.85,0.83,0.78); b.colors['brick']=(0.55,0.30,0.22)
EAVE=3.9; RIDGE=6.2
b.walls(EAVE); band(b,0,0.4,'stone',0.07)
# ridge NE-SW long axis, jerkin-head approximated hip=True
b.gable_roof(EAVE,RIDGE,axis=[0.82,0.57],hip=True)
# front NW long side: edges 15-19 chain approx; place double doors manually NW face
# NW face line from (-0.2,5.1) to (10.2,5.1)?? use panels on longest edges
panels(b,13,3,1.1,3.1,w=1.0)
panels(b,10,3,1.1,3.1,w=1.0)
# double doors on NW side (toward Front St, -y? footprint NW is +y side edges 15..19)
for (x,y) in [(-0.6,4.2),(2.2,7.4)]:
    b.box('door',x,y,0.05,3.1,2.4,0.25,yaw=0.61)
# centre front gable dormer (photo WELCOME sign gable)
b.box('accent',0.8,5.9,3.9,5.1,2.4,1.5,yaw=0.61)
win(b,0.4,6.65,4.2,4.9,w=0.6,yaw=0.61)
# bell tower on ridge centre
b.box('accent',1.5,0.8,RIDGE-0.4,RIDGE+2.2,1.35,1.35,yaw=0.61)
b.box('glass',1.5,0.8,RIDGE+1.45,RIDGE+2.1,1.48,1.48,yaw=0.61)
apex=[1.5,RIDGE+3.35,-0.8]  # 11ft above ridge per text
cs=[[0.7,0.0],[2.3,0.0],[2.3,1.6],[0.7,1.6]]
for i in range(4):
    a,c=cs[i],cs[(i+1)%4]; b.tri('roof',[a[0],RIDGE+2.2,-a[1]],[c[0],RIDGE+2.2,-c[1]],apex)
# chimneys E/SE slope
b.box('brick',-2.5,-1.5,4.8,7.0,0.5,0.5); b.box('brick',5.5,3.2,4.8,7.0,0.5,0.5)
finish(b,ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
