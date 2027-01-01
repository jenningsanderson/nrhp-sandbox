#!/usr/bin/env python3
"""Rosamund (06000793), 527 Seminary Ave., Tahlequah.
Evidence: c.1887 Rosamund, 2-story Folk Victorian gabled-ell weatherboard light blue, cross-gabled asphalt roof, stone/concrete foundation, 1-story front porch wing shed roof 6 turned columns spindled balustrade, hipped bay front gable, 2/2 windows shutters, spindled gable trusses, rear additions. Photos p1/p3 viewed.
Match: score36.7 dist3.3m area198 margin34.7; plausible. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 16.35m at 3.0deg, v depth 11.65m, front facade at +v, centre offset (-0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000793"; NAME='Rosamund'; GERS="9b6d2f94-615e-479f-8c08-1fca7bf66b3e"
ANG=3.0; EAVE=6.4; TOTAL=8.8; W=16.35; D=11.65; CU=-0.0; CV=-0.0
WALL=[0.62, 0.72, 0.78, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-94.97076400,35.91821090)
FOOTPRINTS=[{"gersId": "9b6d2f94-615e-479f-8c08-1fca7bf66b3e", "version": 4, "outline": [[-94.9706682, 35.9181612], [-94.9706752, 35.9182685], [-94.9708598, 35.9182606], [-94.9708528, 35.9181533], [-94.9706682, 35.9181612]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001a91836d1fbe57c0623a634e86f5414073c2df8a1fbe57c037397cd289f541401280249122be57c0491a379089f54140b94ec87322be57c0741b1e0c86f541401a91836d1fbe57c0623a634e86f54140",-94.97076400,35.91821090)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="v",over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 1
        if abs(t-0.5)>0.6/4: s.win(F,t,1.05,0.95,2.65)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.65); s.win(Rt,t,0.95,0.95,2.65)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.65)  # rear floor 1
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 2
        s.win(F,t,1.05,4.15,5.85)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.15,5.85); s.win(Rt,t,0.95,4.15,5.85)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.15,5.85)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-7.52,CU+7.52,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-7.52,CU+7.52,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(5): s.column(CU-7.52+15.04*(i+0.5)/5,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.box(CU+W*0.18,CU+W*0.42,V1,V1+1.15,0,3.4,mat="wall")  # projecting bay window
    s.roof_hip(CU+W*0.18,CU+W*0.42,V1,V1+1.15,3.4,4.2,inset=0.55,over=0.18)
    s.win(((CU+W*0.18,V1+1.15),(CU+W*0.42,V1+1.15)),0.5,1.5,0.95,2.65)
    s.chimney(4.09,-0.00,5.800000000000001,9.55,0.75,mat="wall")
    s.dormer(U0+W*0.28,V1-1.15,"N",5.5,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.5,V1-1.15,"N",5.5,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.72,V1-1.15,"N",5.5,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.8m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
