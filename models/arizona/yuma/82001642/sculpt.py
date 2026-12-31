#!/usr/bin/env python3
"""Levy, Henry, House (82001642), 602 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from northeast). 1916 one-and-a-half-story frame Bungaloid, rectangular plan 53 ft deep x 28 ft wide, main roof gabled ridge parallel to street, single gabled dormer centred front roof plane, rectangular ventilators main gables, front porch full width recessed under roof on round/tapered columns on rectangular piers, stucco walls, shingled roof, broad roof/deep overhangs.
MATCH: Score 35.4, dist 4.6 m, area 86.2 m2, footprint 7.2x12.9 m vs documented 16.2x8.5 m: proportions truncated/rotated, front fragment; 237 m2 merged candidate at 7.8 m rejected oversize. Modelled on chosen footprint with ridge parallel street. Identity held, footprint too-small.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -3.6..2.2, v -6.4..6.4 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001642"; NAME="Levy, Henry, House"; GERS="1de9f8bf-d5ad-48af-aa0c-39e479406713"
ANG=0; EAVE=3.4; TOTAL=5.9
U0=-12.0; U1=2.2; V0=-4.25; V1=4.25; CU=-4.9; CV=0.0
WALL=[0.87, 0.82, 0.72, 1]; ROOF=[0.44, 0.39, 0.35, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="stucco"
ANCHOR=(-114.62232603,32.71594375)
FOOTPRINTS=[
 {'gersId': '1de9f8bf-d5ad-48af-aa0c-39e479406713', 'version': 4, 'outline': [[-114.6223601, 32.7158853], [-114.6222877, 32.7158872], [-114.622292, 32.7160022], [-114.6223643, 32.7160003], [-114.6223601, 32.7158853]]},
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
PTS=footprint_from_wkb("0103000000010000000500000075f574bfd4a75cc0f4972721a25b4040ff0cca8fd3a75cc000d01731a25b4040ff23d3a1d3a75cc0996ec8f5a55b4040abac12d1d4a75cc08d36d8e5a55b404075f574bfd4a75cc0f4972721a25b4040",-114.62232603,32.71594375)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((2.2,-4.25),(2.2,4.25))  # modelled front wall
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 5: remodelled to documented 28 ft wide x 53 ft deep plan,
    # anchored at the front (east) facade; truncated footprint placement
    # inference flagged in README. Detached unevidenced chimney removed.
    s.walls(-12.0,2.2,-4.25,4.25,0,3.4)
    FR.gable(s.B,-12.0,3.6,-4.25,4.25,3.4,5.9,axis='v',over=0.55)  # ridge parallel street, deep overhang
    s.win(F,0.5,1.05,0.15,2.65,'door')
    for t in (0.16,0.84):
        s.win(F,t,1.25,0.9,2.6)
    for t in (0.2,0.45,0.7,0.9):
        s.win(((-12.0,4.25),(2.2,4.25)),t,0.95,0.9,2.6)
        s.win(((2.2,-4.25),(-12.0,-4.25)),t,0.95,0.9,2.6)
    s.win(((-12.0,4.25),(2.2,4.25)),0.5,0.65,4.2,5.0)  # rectangular gable ventilators
    s.win(((2.2,-4.25),(-12.0,-4.25)),0.5,0.65,4.2,5.0)
    FR.slab(s.B,2.2,3.6,-4.35,4.35,0,0.28,mat='trim')  # recessed full-width front porch
    for v in (-3.6,-1.8,0.0,1.8,3.6):
        s.box(3.02,3.58,v-0.3,v+0.3,0,0.78,mat='trim')  # rectangular piers
        s.column(3.3,v,0.78,3.18,0.15)  # round/tapered columns on piers
    s.dormer(2.7,0.0,'E',4.05,w=1.8,h=1.35,depth=1.8)  # centred front gabled dormer
    s.band(-12.0,2.2,-4.25,4.25,3.15,3.4,mat='trim',off=0.06)
    s.steps(F,0.5,w=1.9,top=0.36,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5 story bungalow roof from sheet/photo; Overture height 3.5 m below ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
