#!/usr/bin/env python3
"""Danish Lutheran Church, 113 W. 4th St. Alta (11000814). Evidence: 1887, 35x26 ft (also stated 24x36 ft), 10x10 ft entrance vestibule/coal storage south, stone foundation, simple wood/weatherboard siding (graying), Gothic colourful glass windows, round window above vestibule, rectangular door with transom in Gothic arch surround, congregation faced north, north facade on north lot line. Photos in nomination Text viewed: steep gable, three tall Gothic side windows, stone foundation, no steeple. Match: Index match retained but outline 29.9x23.4 m / 455 m2 is far larger than 35x26 ft church + vestibule: merged/too-big. Church placed in west lobe at documented dimensions. Anchor = footprint ring vertex-mean, unverified. Stage-5 fix per independent JUDGE.md (2026-12-31); held pending re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e3ce5a72-4cf3-4ff9-96f7-3fac0c1d6329', 'version': 4, 'outline': [[-95.3048218, 42.6734445], [-95.305052, 42.673449], [-95.3050583, 42.673273], [-95.3049164, 42.6732703], [-95.3049136, 42.6733506], [-95.3046987, 42.6733464], [-95.3046939, 42.6734795], [-95.3048205, 42.6734819], [-95.3048218, 42.6734445]]},
]
import math, sys
from pathlib import Path
REF="11000814"; NAME='Danish Lutheran Church'; GERS="e3ce5a72-4cf3-4ff9-96f7-3fac0c1d6329"
ANG=0; EAVE=3.9; TOTAL=7.4
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="wood"  # stage-5: darkened Gothic glazing (judge: read pale/washed-out)
ANCHOR=(-95.3048719, 42.6733869)
WKB="01030000000100000009000000e7864b3382d357c0e695eb6d3356454015e5d2f885d357c00f43ab9333564540e5773f1386d357c0d12346cf2d564540e68013c083d357c01eef9fb82d564540c30655b483d357c0f9de3a5a305645408fe8f92e80d357c08e70ff36305645409bf2d71a80d357c06283859334564540a0a9d72d82d357c05679a7a734564540e7864b3382d357c0e695eb6d33564540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-14.6,-7.3,-5.5,5.2,0,EAVE)  # nave 7.3 x 10.7 m, N-S
    s.roof_gable(-14.6,-7.3,-5.5,5.2,EAVE,TOTAL,axis="v",over=0.35)
    s.walls(-12.45,-9.45,-8.5,-5.5,0,3.4)  # 10x10 ft south vestibule
    s.roof_gable(-12.45,-9.45,-8.5,-5.5,3.4,5.6,axis="v",over=0.28)
def openings(s):
    W=((-14.6,5.2),(-14.6,-5.5)); E=((-7.3,-5.5),(-7.3,5.2))
    for v in (-3.2,0.0,3.2):
        s.win(W,(5.2-v)/10.7,0.95,1.15,3.55,kind="gothic")
        s.win(E,(v+5.5)/10.7,0.95,1.15,3.55,kind="gothic")
    S=((-12.45,-8.5),(-9.45,-8.5))
    # stage-5: rectangular door + transom in its Gothic arch surround (judge/text)
    s.win(S,0.5,1.45,0.25,3.5,kind="gothic")  # Gothic arch surround, door drawn over it
    s.win(S,0.5,1.15,0.3,2.7,kind="door"); s.steps(S,0.5,w=2.0,top=0.3,n=3)
    s.win(S,0.5,0.95,2.82,3.22)  # door transom
    s.win(S,0.5,0.85,4.15,5.0,kind="disc")  # round window above vestibule
    # stage-5: invented north gable Gothic window deleted -- rear photo shows a
    # blank north gable (judge). Merged 455 m2 footprint/anchor remain unverified.
def refinement(s):
    s.band(-14.6,-7.3,-5.5,5.2,0,0.65,mat="trim",off=0.09)  # stone foundation
    s.band(-12.45,-9.45,-8.5,-5.5,0,0.65,mat="trim",off=0.09)
    s.band(-14.6,-7.3,-5.5,5.2,3.6,3.9,off=0.08)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 held pending re-judge; north gable window deleted (blank in rear photo), Gothic glazing darkened, door transom in Gothic arch surround added; merged footprint placement/anchor still unverified.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
