#!/usr/bin/env python3
"""Barnes-Steverson House (78003083), 3 Adams St., SE, Idabel.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1911-12 Barnes-Steverson (Stevenson) house, wood over concrete/brick basement, neo-romantic Greek Revival, two circular towers at front corners, balustraded veranda wrapping north/east with column-supported second-floor balcony under extended north gable, screened rear porch, leaded-glass windows, full attic. Photos front north/rear south viewed.
MATCH: nearest 9.6m score30.4 area209m2 18.5x11.4m; assumptive <=25m on Adams St, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.5m at 0deg, v depth 11.4m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78003083"; NAME="Barnes-Steverson House"; GERS="d77215a3-1140-42bd-881a-edab626d2512"
ANG=0; EAVE=7.0; TOTAL=10.2; W=16.5; D=11.4; OU=0; OV=0
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-94.8234691,33.8938273)
FOOTPRINTS=[{'gersId': 'd77215a3-1140-42bd-881a-edab626d2512', 'version': 4, 'outline': [[-94.8235103, 33.8937523], [-94.8233897, 33.8937502], [-94.8233855, 33.8939171], [-94.8235088, 33.8939193], [-94.8235115, 33.8938125], [-94.8235088, 33.8938124], [-94.8235103, 33.8937523]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d39a8b64b4b457c0c69cb17966f240404057b66ab2b457c090e5136866f240400aa01859b2b457c0e7ea22e06bf24040f7fd405eb4b457c0b16197f26bf2404050189469b4b457c0c520b07268f24040f7fd405eb4b457c03061d97168f24040d39a8b64b4b457c0c69cb17966f24040",-94.8234691,33.8938273)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+2.2,U1-2.2,V0,V1-1.6,0,EAVE); s.roof_gable(U0+2.2,U1-2.2,V0,V1-1.6,EAVE,TOTAL,axis='v',over=0.4)
    s.cyl(U0+1.9,V1-1.9,2.15,0,7.8); s.cyl(U1-1.9,V1-1.9,2.15,0,7.8)
    s.cone(U0+1.9,V1-1.9,2.55,7.8,9.7); s.cone(U1-1.9,V1-1.9,2.55,7.8,9.7)
    # Stage 2: openings/features
    s.win(F,.5,1.5,0.3,3.0,'door')
    for t in (.3,.7): s.win(F,t,1.2,1.1,3.1); s.win(F,t,1.2,4.1,6.2)
    for t in (.25,.55,.85):
     s.win(Lf,t,1.0,1.2,3.1); s.win(Lf,t,1.0,4.2,6.2); s.win(Rt,t,1.0,1.2,3.1); s.win(Rt,t,1.0,4.2,6.2)
    s.win(Bk,.5,3.6,0.8,3.2)
    # Stage 3: materials/refinement
    s.box(U0+1.2,U1-1.2,V1-1.6,V1+0.4,3.35,3.6,mat='roof')
    for i in range(6): s.column(U0+1.8+i*(W-3.6)/5,V1+0.15,0.3,3.35,0.1)
    s.rail(((U0+1.4,V1+0.15),(U1-1.4,V1+0.15)),3.6,4.45,n=15)
    s.chimney(OU,OV-2,8.6,10.6,0.75); s.steps(F,.5,w=2.6,top=0.4,n=2)
    # Stage 5 fix: wrap balustraded veranda to east side, second-floor balcony
    # rails front+east, larger circular towers (above), basement band.
    s.box(U1-1.0,U1+1.15,V0+0.6,V1-1.4,3.35,3.6,mat='roof')
    for i in range(5): s.column(U1+0.85,V0+1.1+i*(D-3.0)/4,0.3,3.35,0.11)
    s.rail(((U1+0.95,V0+0.8),(U1+0.95,V1-1.6)),3.6,4.5,n=13)
    s.rail(((U1+0.95,V0+0.8),(U1+0.95,V1-1.6)),0.35,1.15,n=13)
    s.band(U0+2.2,U1-2.2,V0,V1-1.6,0.0,0.65,mat='accent',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
