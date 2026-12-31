#!/usr/bin/env python3
"""Connor House (82001629), 281 S. 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front from west (sheet) / front elevation). 1896 one-story adobe house 25 ft wide x 55 ft deep, wood-frame front porch and rear additions, gabled roof composition shingles, plastered painted walls, discrete doors/windows, louvered ventilators upper gables, plain detailing, symmetrical front with two doorways into side-by-side rooms.
MATCH: Point-in-footprint score 90.0 but footprint 686.8 m2 (33.6x35.7 m, named Democratic Party of Yuma) is a merged complex vs documented 128 m2 house; house subset modelled at east strip near NRHP point, rest of merged footprint not modelled. Identity held: merged.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u 3.5..15.0, v 8.5..16.2 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001629"; NAME="Connor House"; GERS="36fba6c9-0aaf-4388-aec2-0b4afd3ccd95"
ANG=0; EAVE=3.2; TOTAL=5.2
U0=3.5; U1=15.0; V0=8.5; V1=16.2; CU=9.25; CV=12.35
WALL=[0.89, 0.85, 0.77, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.26, 0.28, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-114.62116957,32.72176972)
FOOTPRINTS=[
 {'gersId': '36fba6c9-0aaf-4388-aec2-0b4afd3ccd95', 'version': 2, 'outline': [[-114.6211354, 32.7217344], [-114.621366, 32.7217341], [-114.6213658, 32.7216259], [-114.6210069, 32.7216263], [-114.6210075, 32.7219489], [-114.6211358, 32.7219487], [-114.6211354, 32.7217344]]},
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
PTS=footprint_from_wkb("01030000000100000007000000d358b1aec0a75cc0f832f6ca615c40402a36e675c4a75cc039f471c8615c404096760f75c4a75cc02939cc3c5e5c4040c885b993bea75cc07c3727405e5c404087c43d96bea75cc00c7151d2685c4040fdd75eb0c0a75cc0e2f1a3d0685c4040d358b1aec0a75cc0f832f6ca615c4040",-114.62116957,32.72176972)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((13.2,8.5),(13.2,16.2))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(3.5,13.2,8.5,16.2,0,3.2)
    FR.gable(s.B,3.5,13.2,8.5,16.2,3.2,5.2,axis='u',over=0.4)
    # Stage 2: openings/features
    s.win(F,0.3,1.0,0.15,2.6,'door'); s.win(F,0.7,1.0,0.15,2.6,'door')  # twin doorways
    s.win(F,0.08,0.85,0.95,2.55); s.win(F,0.5,0.85,0.95,2.55); s.win(F,0.92,0.85,0.95,2.55)
    s.win(F,0.5,0.6,3.9,4.6)  # louvered gable ventilator
    for t in (0.25,0.55,0.85):
        s.win(N,t,0.85,0.95,2.55); s.win(S,t,0.85,0.95,2.55)
    s.win(W,0.5,0.6,3.9,4.6)
    # Stage 3: materials/refinement
    s.box(13.2,15.0,8.4,16.3,0,0.25,mat='trim')  # frame front porch
    for v in (9.0,11.4,13.8,15.8):
        s.column(14.75,v,0.25,2.85,0.09)
    s.roof_shed_u(13.0,15.1,8.35,16.35,3.25,2.85,over=0.1)
    s.band(3.5,13.2,8.5,16.2,3.0,3.2,mat='trim',off=0.05)
    # Stage 5: documented rear addition westward + louver slats on gable vent
    s.walls(0.5,3.5,9.5,15.2,0,2.7)
    FR.slab(s.B,0.35,3.65,9.35,15.35,2.7,2.88,mat='roof')
    s.win(((0.5,15.2),(0.5,9.5)),0.5,0.9,0.9,2.4)
    for hh in (4.02,4.22,4.42):
        s.box(13.18,13.34,12.02,12.68,hh,hh+0.08,mat='trim')
    s.steps(((15.0,8.5),(15.0,16.2)),0.3,w=1.6,top=0.32,n=2); s.steps(((15.0,8.5),(15.0,16.2)),0.7,w=1.6,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + gable from sheet/photo; Overture height 5.8 m is merged-complex value, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
