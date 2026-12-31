#!/usr/bin/env python3
"""Methodist Parsonage (82001646), 248 S. 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from east). 1893/1898 one-story adobe parsonage, main body 26 ft wide x 30 ft deep, frame rear addition about 10x30 ft, plastered walls, truncated hip roof dormers gabled east face and shed south face, symmetrical front entry flanked casement windows, discrete openings, porch and roofing replaced 1938 remodel.
MATCH: Point-in-footprint score 90.0, area 214.2 m2, footprint 15.5x15.3 m vs documented main+addition about 102 m2: oversize/merged, main block subset modelled with rear addition. Identity probable.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -4.0..7.0, v -5.0..5.5 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001646"; NAME="Methodist Parsonage"; GERS="feeabcab-db62-4fda-b391-603720411a7f"
ANG=0; EAVE=3.4; TOTAL=5.6
U0=-4.0; U1=7.0; V0=-5.0; V1=5.5; CU=1.5; CV=0.25
WALL=[0.89, 0.85, 0.77, 1]; ROOF=[0.43, 0.39, 0.35, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="stucco"
ANCHOR=(-114.62109711,32.72251076)
FOOTPRINTS=[
 {'gersId': 'feeabcab-db62-4fda-b391-603720411a7f', 'version': 2, 'outline': [[-114.6209978, 32.722449], [-114.6209996, 32.7225872], [-114.6211154, 32.722585], [-114.6211142, 32.7225557], [-114.6211636, 32.7225526], [-114.621161, 32.7224535], [-114.6211123, 32.7224545], [-114.621113, 32.7224486], [-114.6209978, 32.722449]]},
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
PTS=footprint_from_wkb("01030000000100000009000000d4788e6dbea75cc092037635795c404010351b75bea75cc00d41c4bc7d5c4040af82ce5ac0a75cc043ca4faa7d5c40403205c655c0a75cc0ea8486b47c5c4040cdddf824c1a75cc0e451859a7c5c40403e23111ac1a75cc0bcb0355b795c40402ce9cd4dc0a75cc08c2c9963795c4040b587bd50c0a75cc03f051b32795c4040d4788e6dbea75cc092037635795c4040",-114.62109711,32.72251076)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=E
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-1.0,7.0,-5.0,5.5,0,3.4)
    FR.hip(s.B,-1.0,7.0,-5.0,5.5,3.4,5.6,inset=2.9,over=0.45)
    s.walls(-4.5,-1.0,-4.4,4.8,0,2.9)  # frame rear addition
    s.box(-4.65,-0.85,-4.55,4.95,2.9,3.08,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.5,1.05,0.15,2.65,'door')
    s.win(F,0.16,1.0,0.9,2.6); s.win(F,0.84,1.0,0.9,2.6)  # flanking casements
    for t in (0.3,0.7):
        s.win(((-1.0,5.5),(7.0,5.5)),t,0.95,0.9,2.6); s.win(((7.0,-5.0),(-1.0,-5.0)),t,0.95,0.9,2.6)  # modelled main-block walls
    s.win(((-4.5,4.8),(-4.5,-4.4)),0.5,0.95,0.15,2.55,'door')  # rear addition west wall
    # Stage 3: materials/refinement
    s.dormer(7.0,0.25,'E',3.85,w=1.6,h=1.3,depth=1.8)  # gabled east dormer
    # Stage 5: true shed-roof south dormer, distinct from east gable dormer
    s.walls(1.9,4.1,-5.0,-3.5,3.85,4.95,sides='ESW')
    s.roof_shed_v(1.9,4.1,-5.05,-3.45,4.95,5.35,over=0.12)
    s.win(((4.1,-5.0),(1.9,-5.0)),0.5,1.35,4.05,4.8)
    FR.slab(s.B,7.0,8.6,-3.4,3.9,0,0.25,mat='trim')  # replacement porch
    for v in (-3.0,-0.9,1.4,3.5):
        s.column(8.35,v,0.25,2.9,0.11)
    s.roof_shed_u(6.85,8.7,-3.5,4.0,3.35,2.9,over=0.1)
    s.band(-1.0,7.0,-5.0,5.5,3.18,3.4,mat='trim',off=0.05)
    s.steps(F,0.5,w=1.8,top=0.34,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + truncated hip/dormers from sheet/photo; Overture height 5.7 m near total.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
