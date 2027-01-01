#!/usr/bin/env python3
"""Logan, Leonard M., House (05001165), 531 Summit, Tahlequah.
Evidence: 1909 Leonard Logan House, 2-story Queen Anne Free Classic white false-bevel drop siding, gray composite hip/gable-on-hip roof, full-width front porch wraps SE corner partial balcony, composite posts/concrete bases, 3-sided side bays, wave concrete stairs, lattice. Photos p1/p3 viewed.
Match: score34.8 dist5.2m area227 margin25.7; footprint plausible house+porch. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.64m at 0.9deg, v depth 9.65m, front facade at +v, centre offset (-0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05001165"; NAME='Logan, Leonard M., House'; GERS="1c6c49a1-7c4f-426a-a3a7-637b7fa2c6b6"
ANG=0.9; EAVE=6.6; TOTAL=9.2; W=22.64; D=9.65; CU=-0.0; CV=0.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-94.97411170,35.91914537)
FOOTPRINTS=[{"gersId": "1c6c49a1-7c4f-426a-a3a7-637b7fa2c6b6", "version": 4, "outline": [[-94.9742407, 35.9191882], [-94.9742389, 35.9190991], [-94.9739827, 35.9191026], [-94.9739845, 35.9191916], [-94.9742407, 35.9191882]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a83baaf559be57c03fef7cf5a7f541406d7f1dee59be57c03a24100aa5f54140aad788bb55be57c094556c27a5f54140e69315c355be57c003610212a8f54140a83baaf559be57c03fef7cf5a7f54140",-94.97411170,35.91914537)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 1
        if abs(t-0.5)>0.6/4: s.win(F,t,1.05,0.95,2.75)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.75); s.win(Rt,t,0.95,0.95,2.75)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.75)  # rear floor 1
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 2
        s.win(F,t,1.05,4.25,6.05)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.25,6.05); s.win(Rt,t,0.95,4.25,6.05)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.25,6.05)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-10.41,CU+10.41,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-10.41,CU+10.41,V1,V1+2.0,2.86,3.04,mat="roof")  # porch roof tier 1
    for i in range(8): s.column(CU-10.41+20.83*(i+0.5)/8,V1+1.75,0.0,2.86,0.11,mat="trim")
    s.rail(((CU-10.41,V1+1.88),(CU+10.41,V1+1.88)),0.05,0.95,n=20)
    s.box(CU-10.41,CU+10.41,V1,V1+2.0,5.9,6.08,mat="roof")  # porch roof tier 2
    for i in range(8): s.column(CU-10.41+20.83*(i+0.5)/8,V1+1.75,3.04,5.9,0.11,mat="trim")
    s.rail(((CU-10.41,V1+1.88),(CU+10.41,V1+1.88)),3.09,3.99,n=20)
    s.dormer(U0+W*0.28,V1-1.15,"N",5.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.5,V1-1.15,"N",5.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.72,V1-1.15,"N",5.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.chimney(5.66,0.00,6.0,9.95,0.75,mat="wall")
    s.box(CU+W*0.18,CU+W*0.42,V1,V1+1.15,0,3.4,mat="wall")  # projecting bay window
    s.roof_hip(CU+W*0.18,CU+W*0.42,V1,V1+1.15,3.4,4.2,inset=0.55,over=0.18)
    s.win(((CU+W*0.18,V1+1.15),(CU+W*0.42,V1+1.15)),0.5,1.5,0.95,2.65)
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.2m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
