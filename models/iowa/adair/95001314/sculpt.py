#!/usr/bin/env python3
"""Loucks Grove Church, 7 mi. N of jct. of IA 25 and IA 92, then 3 mi. E and 1.5 mi. N on unnamed co. rd. Greenfield (95001314). Evidence: 1895, faces west; rectangular 42'4 x 32'3, 31'4.5 high, limestone foundation; west vestibule 16'3 x 6'6 same peak, steep roof peak to 16' sidewalls; white 4-inch lap siding, wood shingles; three Gothic windows N and S (40.5x111 in), ogee-arch ten-pane window over double doors. Photo viewed (tree-obscured white church). Match: Point-in-footprint: L outline total 15.0x9.1 m = main block + west vestibule; vestibule strip is south-offset in ML polygon. Anchor = footprint ring vertex-mean, unverified. Stage-5 fix per independent JUDGE.md (2026-12-31); held pending re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '5d9c5430-b89b-4065-9f35-d14b11a76992', 'version': 4, 'outline': [[-94.3947271, 41.424954], [-94.3947914, 41.424954], [-94.3947914, 41.4249077], [-94.3946117, 41.4249077], [-94.3946117, 41.4249902], [-94.3947271, 41.4249902], [-94.3947271, 41.424954]]},
]
import math, sys
from pathlib import Path
REF="95001314"; NAME='Loucks Grove Church'; GERS="5d9c5430-b89b-4065-9f35-d14b11a76992"
ANG=0; EAVE=4.9; TOTAL=9.55
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.3, 0.38, 0.42, 1]; TEXTURE="wood"
ANCHOR=(-94.39471007, 41.42495063)
WKB="0103000000010000000700000013567435439957c0f62686e464b644407eef2543449957c0f62686e464b644407eef2543449957c0c7a8216063b644409d876e51419957c0c7a8216063b644409d876e51419957c06d0f311466b6444013567435439957c06d0f311466b6444013567435439957c0f62686e464b64440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    # stage-5 (judge): documented proportions -- sanctuary 42'4 x 32'3
    # (12.90 x 9.83 m), west vestibule 16'3 wide x 6'6 deep (4.95 x 1.98 m)
    # CENTRED on the west gable at the same 31'4.5 (9.55 m) peak; the ML
    # outline's south-offset vestibule strip is not followed (wrong-shape).
    s.walls(-4.6,8.3,-4.92,4.92,0,EAVE)  # sanctuary
    s.roof_gable(-4.6,8.3,-4.92,4.92,EAVE,TOTAL,axis="u",over=0.35)
    s.walls(-6.58,-4.6,-2.48,2.48,0,EAVE)  # centred west vestibule
    s.roof_gable(-6.58,-4.6,-2.48,2.48,EAVE,TOTAL,axis="u",over=0.3)
def openings(s):
    S=((-4.6,-4.92),(8.3,-4.92)); N=((8.3,4.92),(-4.6,4.92))
    for u in (-2.5,1.85,6.2):  # three Gothic windows N and S (documented)
        s.win(S,(u+4.6)/12.9,1.03,1.2,4.02,kind="gothic")
        s.win(N,(8.3-u)/12.9,1.03,1.2,4.02,kind="gothic")
    W=((-6.58,2.48),(-6.58,-2.48))  # centred west face
    s.win(W,0.5,1.7,0.35,2.75,kind="door"); s.steps(W,0.5,w=2.4,top=0.35,n=3)
    s.win(W,0.5,0.95,3.4,5.9,kind="gothic")  # ogee ten-pane window over double doors
    # stage-5: invented east gable Gothic window deleted (judge)
def refinement(s):
    s.band(-4.6,8.3,-4.92,4.92,0,0.8,mat="trim",off=0.09)  # limestone foundation
    s.band(-6.58,-4.6,-2.48,2.48,0,0.8,mat="trim",off=0.09)
    s.band(-4.6,8.3,-4.92,4.92,4.55,4.9,off=0.08)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 held pending re-judge; vestibule centred on west gable at full 9.55 m peak with documented 42x32 ft sanctuary / 16x6.5 ft vestibule proportions (ML outline south-offset, wrong-shape, not followed), east gable window deleted, ogee window over west double doors.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
