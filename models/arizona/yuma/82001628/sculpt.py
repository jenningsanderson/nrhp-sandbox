#!/usr/bin/env python3
"""Caruthers House (82001628), 441 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from west). 1895/1906 one-and-a-half-story frame Bungaloid, asymmetrical massing irregular plan, main roof bellcast gable, other roofs primarily flat, shed dormer north face, oriel-like ventilator/window centred in front gable, banded multi-pane windows, exposed ornamentally cut roof joists under eaves, stucco walls, clapboard gables, shingle roof.
MATCH: Nearest candidate 9.8 m, score 30.2, area 94.3 m2, east side of 2nd Ave matching front-from-west; 754 m2 merged candidate at 10.9 m rejected on size. Footprint likely main block only, smaller than expected for house: partial. Identity held.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -3.5..8.4, v -4.7..3.8 m about anchor, front west. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001628"; NAME="Caruthers House"; GERS="7e065de3-4f5b-4eef-b5b2-3ab270adb336"
ANG=0; EAVE=3.4; TOTAL=5.9
U0=-3.5; U1=8.4; V0=-4.7; V1=3.8; CU=2.45; CV=-0.45
WALL=[0.85, 0.8, 0.71, 1]; ROOF=[0.44, 0.39, 0.35, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="stucco"
ANCHOR=(-114.62190389,32.71915444)
FOOTPRINTS=[
 {'gersId': '7e065de3-4f5b-4eef-b5b2-3ab270adb336', 'version': 2, 'outline': [[-114.6218146, 32.719189], [-114.6219285, 32.719189], [-114.6219286, 32.7191694], [-114.6219415, 32.7191694], [-114.6219415, 32.719147], [-114.6219309, 32.719147], [-114.6219309, 32.7191124], [-114.6218146, 32.7191123], [-114.6218146, 32.719189]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame, install_panelization
from manual_lib import Builder
# Stage-5 fix: panelize large wall/roof planes (<=2.4 m) so openings/features
# are not hidden/twisted by single-quad painter sorting in renders/viewers.
PANEL=[True,2.4]
if not getattr(Builder,'_nrhp_panelized',False):
    install_panelization(Builder,PANEL); Builder._nrhp_panelized=True
FR=Frame(0,0,ANG,panel=PANEL)
PTS=footprint_from_wkb("0103000000010000000900000038cb76cfcba75cc04c5299620e5c4040d2fc31adcda75cc04c5299620e5c40409d5c9dadcda75cc058a42ebe0d5c40409da1b8e3cda75cc058a42ebe0d5c40409da1b8e3cda75cc01d0247020d5c4040ccf742b7cda75cc01d0247020d5c4040ccf742b7cda75cc0f41208e00b5c404038cb76cfcba75cc05f5331df0b5c404038cb76cfcba75cc04c5299620e5c4040",-114.62190389,32.71915444)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((-3.5,3.8),(-3.5,-1.2))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-3.5,8.4,-1.2,3.8,0,3.4)
    FR.gable(s.B,-3.5,8.4,-1.2,3.8,3.4,5.9,axis='u',over=0.55)
    FR.slab(s.B,-3.85,8.75,-1.55,4.15,3.28,3.46,mat='roof')  # bellcast eave flare
    FR.slab(s.B,-3.65,8.55,-1.35,3.95,3.08,3.28,mat='roof')  # bellcast lower step
    s.walls(-2.5,8.4,-4.7,-1.2,0,2.9)  # flat-roof wing
    FR.slab(s.B,-2.65,8.55,-4.85,-1.05,2.9,3.08,mat='roof')
    # Stage 2: openings/features
    s.walls(-4.05,-3.5,0.55,2.05,3.55,5.0)  # stage-5 projecting oriel in front gable
    FR.gable(s.B,-4.15,-3.4,0.45,2.15,5.0,5.55,axis='u',over=0.1)
    s.win(((-4.05,2.05),(-4.05,0.55)),0.5,1.0,3.85,4.9)  # oriel ventilator/window
    s.win(F,0.35,1.05,0.15,2.65,'door')
    s.win(F,0.78,1.7,0.9,2.6)  # banded windows
    for t in (0.22,0.48,0.74):
        s.win(N,t,1.6,0.9,2.6)
    s.win(((8.4,-4.7),(-2.5,-4.7)),0.3,1.35,0.9,2.55); s.win(((8.4,-4.7),(-2.5,-4.7)),0.62,1.35,0.9,2.55); s.win(((8.4,-4.7),(-2.5,-4.7)),0.88,1.1,0.9,2.55)  # on flat-wing south wall
    s.win(E,0.5,0.95,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.dormer(2.5,3.8,'N',3.9,w=2.6,h=1.15,depth=1.7)  # shed dormer, north face (gablet approx)
    s.brackets(((-3.5,3.8),(8.4,3.8)),3.05,n=12); s.brackets(F,3.05,n=5); s.brackets(((8.4,-1.2),(8.4,3.8)),3.05,n=5)  # exposed cut joists under eaves
    s.band(-3.5,8.4,-1.2,3.8,3.05,3.28,mat='trim',off=0.05)
    s.steps(F,0.35,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5 story bellcast gable from sheet/photo; Overture height 4.4 m below ridge estimate, not used for total.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
