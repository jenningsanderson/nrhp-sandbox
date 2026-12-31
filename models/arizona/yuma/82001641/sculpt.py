#!/usr/bin/env python3
"""Kent, Jerry, House (82001641), 450 3rd Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front facade from east). 1905 two-story frame house, asymmetrical massing irregular plan about 35 ft wide x 40 ft deep, horizontal board exterior, ridged roof cross gables north and south, attic vented through several gable dormers, discrete multi-paned double-hung windows, two-story porch fills southeastern quadrant, square undecorated columns.
MATCH: Nearest candidate 15.1 m, score 24.9, area 192 m2, footprint 19.8x11.0 m vs documented 12.2x10.7 m: depth oversize incl. porch/rear, width convergence good, west side of 3rd Ave front east; rival 237 m2 at 17.3 m. Assumptive nearest, identity held.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -9.0..3.0, v -6.4..4.6 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001641"; NAME="Kent, Jerry, House"; GERS="be345338-a75d-4a4c-babe-e16c474893e8"
ANG=0; EAVE=6.4; TOTAL=8.6
U0=-9.0; U1=3.0; V0=-6.4; V1=4.6; CU=-3.0; CV=-0.9
WALL=[0.87, 0.83, 0.75, 1]; ROOF=[0.43, 0.39, 0.36, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="clapboard"
ANCHOR=(-114.62364074,32.71877295)
FOOTPRINTS=[
 {'gersId': 'be345338-a75d-4a4c-babe-e16c474893e8', 'version': 2, 'outline': [[-114.6236056, 32.7188149], [-114.6237782, 32.7188134], [-114.623777, 32.7187152], [-114.6236128, 32.7187166], [-114.6236132, 32.7187557], [-114.6235665, 32.7187561], [-114.6235671, 32.718806], [-114.6236055, 32.7188057], [-114.6236056, 32.7188149]]},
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
PTS=footprint_from_wkb("010300000001000000090000008f667627e9a75cc052b06b20025c40404c3d66fbeba75cc09a76d613025c4040cfbf5df6eba75cc0ad9113dcfe5b40407d57a945e9a75cc0d10bd2e7fe5b4040a6d65647e9a75cc024a8d02f005c404065187783e8a75cc077a62b33005c40402457fb85e8a75cc09415c3d5015c4040c4060b27e9a75cc0d5d63ed3015c40408f667627e9a75cc052b06b20025c4040",-114.62364074,32.71877295)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=E
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-9.0,3.0,-6.4,4.6,0,6.4)
    FR.gable(s.B,-9.0,3.0,-6.4,4.6,6.4,8.6,axis='u',over=0.4)
    FR.gable(s.B,-5.5,-0.5,-6.4,4.6,6.4,8.3,axis='v',over=0.35)  # cross gables N/S
    # Stage 2: openings/features
    for t in (0.2,0.5,0.8):
        s.win(F,t,0.95,0.95,2.8); s.win(F,t,0.95,3.9,5.75)
    s.win(F,0.5,1.05,0.15,2.7,'door')
    for t in (0.22,0.5,0.78):
        s.win(N,t,0.95,0.95,2.8); s.win(N,t,0.95,3.9,5.75)
        s.win(S,t,0.95,3.9,5.75)
    s.win(W,0.5,0.95,0.15,2.65,'door')
    # Stage 3: materials/refinement
    FR.slab(s.B,3.0,6.9,-6.4,-1.0,0,0.28,mat='trim')  # two-story SE porch, deck
    FR.slab(s.B,3.0,6.9,-6.4,-1.0,3.25,3.5,mat='trim')
    FR.slab(s.B,2.9,7.0,-6.5,-0.9,6.15,6.42,mat='roof')
    for u,v in ((6.6,-6.1),(6.6,-3.7),(6.6,-1.3),(4.8,-6.1)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0.28,3.25,mat='trim'); s.box(u-0.15,u+0.15,v-0.15,v+0.15,3.5,6.15,mat='trim')  # square undecorated columns
    s.dormer(-3.0,4.6,'N',6.7,w=1.2,h=1.1,depth=1.5)
    s.dormer(-3.0,-6.4,'S',6.7,w=1.2,h=1.1,depth=1.5)
    s.dormer(3.0,-0.9,'E',6.7,w=1.2,h=1.1,depth=1.5)
    s.dormer(-6.0,4.6,'N',6.7,w=1.2,h=1.1,depth=1.5)  # several gable dormers (documented)
    s.dormer(-6.0,-6.4,'S',6.7,w=1.2,h=1.1,depth=1.5)
    s.dormer(-9.0,-0.9,'W',6.7,w=1.2,h=1.1,depth=1.5)
    for t in (0.55,0.8):  # south lower windows west of porch, modelled wall
        s.win(((3.0,-6.4),(-9.0,-6.4)),t,0.95,0.95,2.8)
    s.band(-9.0,3.0,-6.4,4.6,6.15,6.4,mat='trim',off=0.06)
    s.steps(F,0.5,w=1.9,top=0.38,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two story + cross-gable roof from sheet/photo; Overture height 5.5 m below eave estimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
