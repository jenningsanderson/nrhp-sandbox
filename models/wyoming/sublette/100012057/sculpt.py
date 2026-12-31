#!/usr/bin/env python3
"""Emerson School, 342 East Fork Big Sandy Rd, Boulder vicinity (100012057). NPS Text/Photos not digitized (2025 listing). Evidence: substitute - Sublette County Historic Preservation Board / Pinedale Online Aug 2025 (one-room log building c.1909, operated 1914-1959, restored, excellent condition), Front Range Research (one-room log, Criterion C). Sole candidate in NRHP polygon, 0.7 m, 60.4 m2, 8.6x7.0 m - identity strong. Roof form/openings/chimney INFERRED typical one-room log school, labelled. u ESE along long axis.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '6b798ae0-33a7-4d81-9598-db3561beeaa9', 'version': 4, 'outline': [[-109.505691, 42.618088], [-109.505588, 42.618074], [-109.505572, 42.618136], [-109.505675, 42.61815], [-109.505691, 42.618088]]},
]
import math, sys
from pathlib import Path
REF="100012057"; NAME="Emerson School"
GERS="6b798ae0-33a7-4d81-9598-db3561beeaa9"
ANG=-10; EAVE=3.0; TOTAL=5.5
WALL=[0.48, 0.38, 0.27, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-109.50563149999999,42.618111999999996)
WKB="010300000001000000050000006bb8c83d5d605bc06806f1811d4f45400150c58d5b605bc00341800c1d4f45407e71a94a5b605bc0793d98141f4f4540e8d9acfa5c605bc0de02098a1f4f45406bb8c83d5d605bc06806f1811d4f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0 m, ridge 4.7 m, chimney 5.5 m estimated (no documented heights; nomination not digitized).')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # STAGE1 massing: one-room log schoolhouse c.1909, 8.6x7.0 m footprint,
    # gable roof. NPS nomination not digitized - form from county/press
    # descriptions (one-room log) + footprint; details labelled inferred.
    s.walls(-4.3,4.3,-3.5,3.5,0,3.0)
    s.roof_gable(-4.3,4.3,-3.5,3.5,3.0,4.7,axis="u",over=0.4)
    s.chimney(2.6,0,4.0,5.5,w=0.45,mat="accent")           # stovepipe/chimney (inferred)
    # STAGE2 openings/features (inferred typical one-room school pattern)
    s.win(((-4.3,0.7),(-4.3,-0.7)),0.5,1.1,0,2.4,"door")  # west gable-end door
    for u in (-2.6,0,2.6):
        s.win(((u-0.75,-3.5),(u+0.75,-3.5)),0.5,1.2,1.1,2.6)
    for u in (-1.6,1.6):
        s.win(((u+0.75,3.5),(u-0.75,3.5)),0.5,1.2,1.1,2.6)
    s.win(((4.3,-0.7),(4.3,0.7)),0.5,1.1,1.3,2.7)         # east window
    # STAGE3/5 materials: horizontal log courses on all elevations (the
    # one documented material - log - now legible, was flat clapboard
    # panels), alternating realistic corner log-ends (was exaggerated
    # protruding boxes), foundation, eave trim, door stoop.
    s.band(-4.3,4.3,-3.5,3.5,0,0.35,mat="trim",off=0.1)
    for i in range(6):
        h=0.55+i*0.42
        s.band(-4.3,4.3,-3.5,3.5,h,h+0.1,mat="wall",off=0.05)
    for (u,v) in ((-4.3,-3.5),(-4.3,3.5),(4.3,-3.5),(4.3,3.5)):
        for i in range(6):
            h0=0.35+i*0.44
            if i%2==0: s.box(u-0.38,u+0.38,v-0.2,v+0.2,h0,h0+0.28,"wall")
            else: s.box(u-0.2,u+0.2,v-0.38,v+0.38,h0,h0+0.28,"wall")
    s.band(-4.3,4.3,-3.5,3.5,2.78,3.02,mat="accent",off=0.1)
    s.box(-5.1,-4.3,-0.9,0.9,0,0.28,"trim")
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 log-course/corner fixes applied, pending independent re-judge; nomination not digitized and no substitute photo found - roof/openings/door/chimney INFERRED, identity plausible/unverified; anchor unverified'}))
