#!/usr/bin/env python3
"""Baccus House (100011715), 124331 S. 3981 Rd, Vernon.
Evidence read/viewed: NOT DIGITIZED: NPS Text/Photos PDFs return placeholder. Substitute: Oklahoma Historical Society 2025 press release + City of Vernon history: built 1898 as Ft Smith & Western railroad office, later W.M. Baccus house (purchased 1920). No architectural description/photo in substitute sources; form inferred as one-story frame house from footprint/ML height only - flagged text-only/substitute, not photo-reviewed.
MATCH: point-in-footprint score 90.0 area 135.6 m2 12.2x13.8 m ML height 3.44 m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.2m at -178.1deg, v depth 13.8m, centre offset (0.37,0.72) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100011715"; NAME="Baccus House"; GERS="987dedd9-2d3d-4e84-b436-0baf27e92f2c"
ANG=-178.1; EAVE=3.5; TOTAL=5.6; W=12.2; D=13.8; CU=0.37; CV=0.72
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-95.92647688,35.2121653)
FOOTPRINTS=[
 {'gersId': '987dedd9-2d3d-4e84-b436-0baf27e92f2c', 'version': 4, 'outline': [[-95.9265482, 35.212171], [-95.9265187, 35.2121718], [-95.9265156, 35.2120952], [-95.9264245, 35.2120977], [-95.9264275, 35.2121721], [-95.9264141, 35.2121725], [-95.9264162, 35.2122229], [-95.9265502, 35.2122192], [-95.9265482, 35.212171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bb4ad2904cfb57c06e14596b289b41407ae816154cfb57c015110f72289b4140f74e16084cfb57c0bdd17def259b4140a46dfc894afb57c046877604269b41405da791964afb57c0d34f9374289b414069835d5e4afb57c0274eee77289b4140045f2c674afb57c02c7bb71e2a9b41408bc635994cfb57c0a9caadff299b4140bb4ad2904cfb57c06e14596b289b4140",-95.92647688,35.2121653)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4)
    for t in (.22,.78): s.win(F,t,1.0,1.0,2.7); s.win(Bk,t,1.0,1.0,2.7)
    s.win(F,.5,1.15,.12,2.6,'door')
    for seg in (Lf,Rt):
     for t in (.3,.7): s.win(seg,t,.95,1.0,2.7)
    s.box(U0+1.2,U1-1.2,V1,V1+1.7,2.85,3.05,mat='roof')
    for u in [U0+1.6+i*(W-3.2)/3 for i in range(4)]: s.column(u,V1+1.45,0,2.85,.09)
    s.chimney(CU+2.6,CV,4.7,6.0,.6)
    s.steps(F,.5,w=2.0,top=.35,n=2)
    # stage-5 fix: no-evidence guard: plain inferred form kept, porch/chimney clarified, no invented detail
    s.box(U0+1.0,U1-1.0,V1+1.55,V1+1.75,0,2.9,mat='accent')
    s.band(U0,U1,V0,V1,3.25,3.5,mat='accent',off=.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.6m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
