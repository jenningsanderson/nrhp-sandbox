#!/usr/bin/env python3
"""Jackson, E.B., House (82001640), 572 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation (sheet)). 1906 one-story rusticated concrete-block duplex, rectangular 30 ft wide x 60 ft deep, hipped roof asphalt shingles, exposed rafters, small cross-gabled dormers with ventilators north/south roof planes below ridge, recessed front porch wood posts, two entry doors each flanked by large rectangular window symmetrically in main facade, frame rear addition + apartment back of lot.
MATCH: Near-tied candidates 13.6 m/132 m2 vs chosen 13.7 m/203 m2; chosen by dimension convergence: footprint 19.3x12.5 m vs documented 18.3x9.1 m + rear addition, nearer footprint only 12.6 m deep rejected on depth. Modelled walls subset to documented width. Identity held: near-tie reassignment.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -6.0..12.0, v -4.6..4.6 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001640"; NAME="Jackson, E.B., House"; GERS="88fb10c1-0de9-4a15-a770-edf5a666d892"
ANG=0; EAVE=3.3; TOTAL=5.4
U0=-6.0; U1=12.0; V0=-4.6; V1=4.6; CU=3.0; CV=0.0
WALL=[0.6, 0.53, 0.45, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="ashlar"
ANCHOR=(-114.62118921,32.71652634)
FOOTPRINTS=[
 {'gersId': '88fb10c1-0de9-4a15-a770-edf5a666d892', 'version': 2, 'outline': [[-114.6210576, 32.7164877], [-114.6210587, 32.7165795], [-114.6212225, 32.7165782], [-114.6212225, 32.7165728], [-114.621264, 32.7165725], [-114.6212628, 32.7164666], [-114.6212127, 32.716467], [-114.6212129, 32.7164864], [-114.6210576, 32.7164877]]},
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
PTS=footprint_from_wkb("01030000000100000009000000aa3b6068bfa75cc03ebe73deb55b40405d59fd6cbfa75cc0f5bd86e0b85b40408542041cc2a75cc066039fd5b85b40408542041cc2a75cc0019a52a8b85b4040a88b14cac2a75cc0425bcea5b85b40402b0e0cc5c2a75cc091d6732db55b40400897e9f2c1a75cc0e5d4ce30b55b40409d56c0f3c1a75cc0af038cd3b55b4040aa3b6068bfa75cc03ebe73deb55b4040",-114.62118921,32.71652634)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((10.2,-4.6),(10.2,4.6))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-6.0,10.2,-4.6,4.6,0,3.3)
    FR.hip(s.B,-6.0,12.0,-4.6,4.6,3.3,5.4,inset=3.4,over=0.45)
    s.walls(-9.0,-6.0,-3.6,3.6,0,2.8)  # frame rear addition
    s.box(-9.15,-5.85,-3.75,3.75,2.8,2.98,mat='roof')
    # Stage 2: openings/features
    for t in (0.3,0.7):
        s.win(F,t,1.0,0.15,2.6,'door')  # two entry doors
    for t in (0.08,0.5,0.92):
        s.win(F,t,1.45,0.85,2.6)  # large windows flanking doors
    for t in (0.25,0.55,0.85):
        s.win(((-6.0,4.6),(10.2,4.6)),t,1.0,0.9,2.55); s.win(((10.2,-4.6),(-6.0,-4.6)),t,1.0,0.9,2.55)  # on modelled side walls
    # Stage 3: materials/refinement
    FR.slab(s.B,10.2,12.0,-4.7,4.7,0,0.25,mat='trim')  # recessed porch
    for v in (-4.2,-1.4,1.4,4.2):
        s.column(11.75,v,0.25,3.05,0.1)
    s.dormer(3.0,4.6,'N',3.7,w=1.5,h=1.25,depth=1.6)  # cross-gabled dormers, enlarged
    s.dormer(3.0,-4.6,'S',3.7,w=1.5,h=1.25,depth=1.6)
    s.win(((2.25,4.6),(3.75,4.6)),0.5,0.55,5.0,5.5,'disc')  # dormer ventilators
    s.win(((3.75,-4.6),(2.25,-4.6)),0.5,0.55,5.0,5.5,'disc')
    s.brackets(((-6.0,4.6),(10.2,4.6)),3.18,n=12); s.brackets(((10.2,-4.6),(-6.0,-4.6)),3.18,n=12)  # exposed rafters
    s.win(((-9.0,3.6),(-9.0,-3.6)),0.5,0.95,0.9,2.4)  # rear addition window
    s.band(-6.0,10.2,-4.6,4.6,3.08,3.3,mat='trim',off=0.05)
    s.steps(((12.0,-4.6),(12.0,4.6)),0.3,w=1.6,top=0.32,n=2); s.steps(((12.0,-4.6),(12.0,4.6)),0.7,w=1.6,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + hip/dormers from sheet/photo; Overture height 5.0 m near total estimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
