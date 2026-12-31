#!/usr/bin/env python3
"""Palace Hotel (87002216), 236 W. Sixty-sixth Ave., Gallup.
Evidence: 1912 two-story modified Richardsonian Romanesque sandstone, hipped roof hidden by parapet with dentilated cornice, three chimneys SW, facade two arched upper windows + small central rectangular, west side arched/rectangular mix, two large arched street openings with awnings. Photo (in 87000879 file) viewed.
MATCH: score 90.0 point-in-footprint but footprint is whole row block (4238m2); Palace corner portion modelled at NRHP point, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20m at 20deg, v depth 24m, front facade at +v, centre offset (-59,-3).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002216"; NAME='Palace Hotel'; GERS="7209c8f7-6bae-4f58-a1e6-45c72ad1bad8"
ANG=20; EAVE=8.6; TOTAL=11.2; W=13; D=24; CU=-60.5; CV=-3
WALL=[0.66, 0.53, 0.39, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.18, 0.13, 0.1, 1]; TEXTURE='stone'
ANCHOR=(-108.7434929,35.52756225)
FOOTPRINTS=[
 {'gersId': '7209c8f7-6bae-4f58-a1e6-45c72ad1bad8', 'version': 2, 'outline': [[-108.7428585, 35.527905], [-108.7442478, 35.5274815], [-108.7441273, 35.5272196], [-108.742738, 35.5276429], [-108.7428585, 35.527905]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008fc360fe8a2f5bc08b321b6492c34140ad4786c1a12f5bc05ddf878384c34140e4631cc89f2f5bc0b5e78dee7bc34140c6dff604892f5bc0b9bb73cd89c341408fc360fe8a2f5bc08b321b6492c34140',-108.7434929,35.52756225)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): correct swapped photo used: facade narrowed 20m to 13m, two large arched upper windows + small centre, two arched street openings with sloped bracketed awnings/valances (floating slabs removed), dentilated parapet hiding hip
    s=UVSculptor(PTS,T,_th)
    # correct photo (in 87000879 file): narrow facade, 2 large arched upper + small centre,
    # 2 large arched street openings with awnings; hip hidden by dentilated parapet
    s.walls(U0,U1,V0,V1,0,8.9)
    s.band(U0,U1,V0,V1,8.15,8.95,mat='wall',off=0.12)
    for i in range(10):
        u=U0+0.6+i*(W-1.2)/9; s.box(u-0.17,u+0.17,V1-0.02,V1+0.32,7.72,8.15,mat='trim')  # dentils
    s.roof_hip(U0+0.9,U1-0.9,V0+0.9,V1-0.9,8.55,9.75,4.4,over=0.05)  # hip hidden behind dentilated parapet
    for t in (0.24,0.76): s.win(F,t,2.15,4.85,7.65,'arch')  # large arched upper windows
    s.win(F,0.5,0.95,5.5,7.0,'rect')  # small central window
    for t in (0.27,0.73):
        s.win(F,t,2.7,0.12,3.85,'arch')  # arched street openings
        u=U0+W*t
        s.roof_shed_v(u-1.65,u+1.65,V1-0.1,V1+1.55,4.35,3.75,over=0.08,mat='roof')  # sloped awning
        s.box(u-1.65,u+1.65,V1+1.42,V1+1.58,3.42,3.78,mat='roof')  # awning valance
        s.brackets(((u-1.45,V1+0.55),(u+1.45,V1+0.55)),3.95,n=3)
    for t in (0.22,0.48,0.74):  # west side arched/rect mix, sparse
        s.win(Lf,t,1.05,5.0,7.2,'arch'); s.win(Lf,t,1.05,1.1,3.4,'rect')
    for i in range(3): s.chimney(U0+2.2+i*1.9,V0+2.6,9.6,11.6,0.75,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.2m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
