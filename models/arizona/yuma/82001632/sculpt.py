#!/usr/bin/env python3
"""Ewing, Frank, House (82001632), 700 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, east elevation). 1920 two-story brick Spanish Colonial Revival, symmetrical rectangular plan about 30 ft wide x 50 ft deep, low-pitched hip roof red mission tiles, boxed cornice paired brackets, plastered walls, paired windows, entry porch semicircular arches, one-story addition southeast corner similar design.
MATCH: Nearest candidate 19.6 m, score 20.4, area 180.5 m2, footprint 17.0x11.0 m vs documented 15.2x9.1 m + SE addition; NW of NRHP point at 7th/2nd corner, front east. Assumptive nearest <=25 m, identity held.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -8.5..8.5, v -5.4..5.4 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001632"; NAME="Ewing, Frank, House"; GERS="2c37e7ab-54e5-4a63-85de-ebb229f52d19"
ANG=0; EAVE=6.2; TOTAL=7.6
U0=-8.5; U1=8.5; V0=-5.4; V1=5.4; CU=0.0; CV=0.0
WALL=[0.88, 0.83, 0.74, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-114.62236387,32.71444415)
FOOTPRINTS=[
 {'gersId': '2c37e7ab-54e5-4a63-85de-ebb229f52d19', 'version': 4, 'outline': [[-114.6224546, 32.7143968], [-114.6222749, 32.7143945], [-114.6222732, 32.7144915], [-114.6224528, 32.7144938], [-114.6224546, 32.7143968]]},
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
PTS=footprint_from_wkb("01030000000100000005000000aa8fd14bd6a75cc0fc2eb65a715b4040c9271a5ad3a75cc09cf86a47715b404058cbf852d3a75cc08fe21c75745b40406fd34444d6a75cc0ee186888745b4040aa8fd14bd6a75cc0fc2eb65a715b4040",-114.62236387,32.71444415)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=E
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-8.5,8.5,-5.4,5.4,0,6.2)
    FR.hip(s.B,-8.5,8.5,-5.4,5.4,6.2,7.6,inset=3.4,over=0.45)
    s.walls(0.5,8.5,-7.6,-5.4,0,3.1)  # SE one-story addition
    FR.hip(s.B,0.5,8.5,-7.6,-5.4,3.1,4.1,inset=1.6,over=0.35)
    # Stage 2: openings/features
    for t in (0.22,0.78):  # stage-5 true paired windows, regular rhythm
        for dt in (-0.045,0.045):
            s.win(F,t+dt,0.75,0.95,2.75); s.win(F,t+dt,0.75,3.85,5.65)
    s.win(F,0.5,1.15,0.15,2.8,'door')
    for t in (0.22,0.5,0.78):
        for dt in (-0.032,0.032):
            s.win(N,t+dt,0.75,0.95,2.75); s.win(N,t+dt,0.75,3.85,5.65)
            s.win(S,t+dt,0.75,3.85,5.65)
    s.win(((8.5,-7.6),(8.5,-5.4)),0.5,1.3,0.95,2.6)
    # Stage 3: materials/refinement
    s.box(8.5,10.3,-2.6,2.6,0,0.3,mat='trim')  # entry porch
    for v in (-2.3,0.0,2.3):
        s.column(10.05,v,0.3,3.15,0.16)
    s.box(8.4,10.45,-2.75,2.75,3.15,3.42,mat='roof')
    s.win(((10.3,-2.6),(10.3,2.6)),0.28,1.5,0.35,3.1,'arch')  # semicircular porch arches
    s.win(((10.3,-2.6),(10.3,2.6)),0.72,1.5,0.35,3.1,'arch')
    s.band(-8.5,8.5,-5.4,5.4,5.85,6.2,mat='trim',off=0.14)  # boxed cornice
    s.brackets(((-8.5,5.4),(8.5,5.4)),5.85,n=18); s.brackets(((8.5,-5.4),(-8.5,-5.4)),5.85,n=18); s.brackets(F,5.85,n=12)  # paired cornice brackets
    s.win(((8.5,-7.6),(0.5,-7.6)),0.35,1.15,0.95,2.6,'arch'); s.win(((8.5,-7.6),(0.5,-7.6)),0.7,1.15,0.95,2.6,'arch')  # SE addition arches
    s.steps(F,0.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two story + low hip from sheet/photo; Overture height 5.7 m below eave estimate, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
