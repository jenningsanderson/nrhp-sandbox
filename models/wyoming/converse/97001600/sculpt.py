#!/usr/bin/env python3
"""Jenne Block, 301 Center St., Douglas (97001600).
Evidence read/seen: NPS nomination Section 7 + Photos (digitized Text+Photos,
fetched to shared Wyoming NPS cache 2026-12-30; photos viewed as contact sheet).
1916 two-story orange-black mottled brick commercial block, documented 100ft N-S x 26ft E-W, canted NW corner entry with terra-cotta pediment and JJ shield parapet ornament, north entry with JENNE BLOCK 1916 panel, west side entry + non-historic storefront south, 9-over-9 west 1st-floor windows, awninged 2nd-floor west windows, cream terra-cotta belt/entablature/cornice, flat parapet roof. Named footprint matches documented dimensions and canted corner.
Local frame u east / v north (angle 0 deg); origin = footprint ring
vertex-mean, never the NRHP point. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures. Status pending-judge."""
FOOTPRINTS=[
 {'gersId': 'b462fd78-bf02-4098-bc51-bc05eb5cc690', 'version': 2, 'outline': [[-105.3838855, 42.759104], [-105.3838845, 42.759372], [-105.3839596, 42.7593722], [-105.3839807, 42.7593575], [-105.3839837, 42.7591042], [-105.3838855, 42.759104]]},
]
import math, sys
from pathlib import Path
REF="97001600"; NAME="Jenne Block"
GERS="b462fd78-bf02-4098-bc51-bc05eb5cc690"
ANG=0; EAVE=8.6; TOTAL=9.5
WALL=[0.42, 0.27, 0.2, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-105.3839388,42.759262)
WKB="0103000000010000000600000027fa7c9491585ac0a321e3512a6145403e3c4b9091585ac0c2bf081a336145400e3f49cb92585ac0ec3eb61b33614540e432c92393585ac0753c66a0326145409d6c5e3093585ac0cda090532a61454027fa7c9491585ac0a321e3512a614540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint bounds in local u/v (m about anchor): u -3.67..4.44, v -17.46..12.18
U0,U1,V0,V1=-3.67,4.44,-17.46,12.18
X0,X1,Y0,Y1=U0,U1,V0,V1
OUTLINE_UV=[(4.36, -17.46), (4.44, 12.16), (-1.7, 12.18), (-3.42, 10.56), (-3.67, -17.44)]

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)

    # Stage 1 massing: canted-corner prism from footprint outline, flat roof.
    s.prism(OUTLINE_UV,0,8.6,mat="wall")
    s.box(X0+0.35,X1-0.35,Y0+0.35,Y1-0.35,8.6,8.82,"roof")

    # Stage 2 openings/features: west/north/canted fenestration and entries.
    for v in (Y0+17,Y0+20.2,Y0+23.4,Y0+26.6):  # west 1st floor, N of centre entry
        s.win(((X0,v+1.5),(X0,v-1.5)),0.5,1.65,1.15,3.75,"rect")
    s.win(((X0,Y0+12.6),(X0,Y0+9.6)),0.5,1.8,1.15,3.75,"rect")  # 15-over-15 S of entry
    s.win(((X0,Y0+16.4),(X0,Y0+13.9)),0.5,1.25,0.75,3.55,"door")  # west side entry
    for v in (Y0+3.2,Y0+6.4):  # non-historic storefront S end west
        s.win(((X0,v+1.4),(X0,v-1.4)),0.5,2.1,0.7,3.3,"rect")
    for i in range(9):  # west 2nd floor awninged windows
        v=Y0+2.6+i*3.15
        s.win(((X0,v+1.2),(X0,v-1.2)),0.5,1.25,5.15,7.55,"rect")
    s.win(((X0+1.8,Y1),(X1,Y1)),0.32,1.6,1.15,3.75,"rect")  # north 1st window
    s.win(((X0+1.8,Y1),(X1,Y1)),0.82,1.25,0.75,3.55,"door")  # north entry
    for t in (0.22,0.52,0.82):
        s.win(((X0+1.8,Y1),(X1,Y1)),t,1.15,5.15,7.55,"rect")
    cant=((X0,Y1-1.7),(X0+1.8,Y1))  # canted NW corner
    s.win(cant,0.5,1.35,0.75,3.6,"door")
    s.win(cant,0.5,1.15,5.15,7.55,"rect")
    s.steps(cant,0.5,w=2.0,top=0.75,n=4)
    s.chimney(X1-1.6,Y0+24,8.8,10.6,w=0.95)

    # Stage 3 materials/refinement: terra-cotta belts/entablature, awnings, corner ornament.
    s.band(X0,X1,Y0,Y1,4.55,4.85,mat="trim",off=0.10)  # midline belt course
    s.band(X0,X1,Y0,Y1,7.62,7.9,mat="trim",off=0.10)   # lintel belt
    s.band(X0,X1,Y0,Y1,8.15,8.6,mat="trim",off=0.14)   # entablature/cornice
    s.band(X0,X1,Y0,Y1,8.6,9.05,mat="wall",off=0.06)   # parapet
    s.band(X0,X1,Y0,Y1,9.05,9.22,mat="trim",off=0.11)  # terra-cotta coping
    for i in range(9):  # sheet-metal awnings, west 2nd floor
        v=Y0+2.6+i*3.15
        s.roof_shed_u(X0-0.95,X0,v-0.85,v+0.85,7.35,7.75,over=0.05,mat="accent")
    s.box(X0-0.15,X0+1.15,Y1-1.55,Y1-0.25,3.85,4.25,"trim")  # canted entry pediment approx
    s.box(X0-0.1,X0+1.0,Y1-1.45,Y1-0.35,9.22,10.05,"trim")   # JJ shield parapet ornament approx
    s.box(X0+0.1,X0+0.8,Y1-1.25,Y1-0.55,9.45,9.85,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions / documented features; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"named footprint, dimensions/canted corner converge; pending-judge"}))
