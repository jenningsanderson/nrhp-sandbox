#!/usr/bin/env python3
"""McIntosh County Courthouse (85000683), 110 N. 1st St., Eufaula.
Evidence read/viewed: Three-story red-brick McIntosh County Courthouse, raised main entrance second floor via concrete stair with brick banisters, stone cornice/frieze + low brick parapet, white wood window frames, square/diamond stone decorations above second windows, plain brick pilasters with stone capitals/bases between bays, small stone pediment over doorways, central projection each side, flat roof, single brick chimney SW; photos show 5-bay front, central entry bay.
MATCH: point-in-footprint score 90.0 area 1177.9 m2 39.8x38.3 m square courthouse. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 39.8m at -1.3deg, v depth 38.3m, centre offset (-2.75,0.88) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000683"; NAME="McIntosh County Courthouse"; GERS="6bc0c5f9-aad2-4f92-9423-46cdc3bc3d67"
ANG=-1.3; EAVE=11.0; TOTAL=12.0; W=39.8; D=38.3; CU=-2.75; CV=0.88
WALL=[0.42, 0.16, 0.11, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.58417148,35.28714873)
FOOTPRINTS=[
 {'gersId': '6bc0c5f9-aad2-4f92-9423-46cdc3bc3d67', 'version': 1, 'outline': [[-95.584041, 35.2873241], [-95.5844137, 35.2873346], [-95.5844189, 35.2872121], [-95.5843206, 35.28721], [-95.5843206, 35.2869861], [-95.5840928, 35.2869818], [-95.5840928, 35.2870135], [-95.5839867, 35.2870093], [-95.5839841, 35.2871952], [-95.5840436, 35.2872206], [-95.584041, 35.2873241]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007ba180ed60e557c0236d3e09c7a441406635b80867e557c02f015361c7a4414084aa871e67e557c0fb41b85dc3a4414043d83a8265e557c0c68a1a4cc3a4414043d83a8265e557c00bf4e4f5bba441400f75c4c661e557c00bc6d2d1bba441400f75c4c661e557c05801bedbbca441402273c00960e557c0ed9282b8bca4414093b8d8fe5fe557c0bac8f3cfc2a441400a5c68f860e557c066de05a5c3a441407ba180ed60e557c0236d3e09c7a44140",-95.58417148,35.28714873)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.35,mat='roof')
    s.box(CU-4.2,CU+4.2,V1-1.2,V1+.7,0,EAVE,mat='wall')
    for t in [.12,.28,.72,.88]:
     for h0,h1 in ((1.1,3.0),(4.6,7.0),(8.2,10.2)): s.win(F,t,1.15,h0,h1); s.win(Bk,t,1.15,h0,h1)
    PF=((CU-4.2,V1+.7),(CU+4.2,V1+.7))
    s.win(PF,.5,1.8,3.4,6.2,'door'); s.win(PF,.5,1.4,8.2,10.2); s.win(PF,.5,1.2,1.1,2.8)
    for seg in (Lf,Rt):
     for t in [.16,.36,.64,.84]:
      for h0,h1 in ((1.1,3.0),(4.6,7.0),(8.2,10.2)): s.win(seg,t,1.1,h0,h1)
    s.band(U0,U1,V0,V1,10.55,11.05,mat='trim',off=.1)
    s.box(CU-2.6,CU+2.6,V1+.7,V1+3.4,3.15,3.45,mat='trim')
    s.steps(((CU-2.6,V1+3.4),(CU+2.6,V1+3.4)),.5,w=4.2,top=3.15,n=7)
    s.chimney(U0+2.2,V0+2.2,10.8,12.6,.8)
    s.column(CU,CV,11.3,14.8,.05,mat='trim')
    # stage-5 fix: flat parapet, raised stair/banisters, pilasters, stone cornice, diamond ornaments, deeper brick
    s.box(U0-.15,U1+.15,V0-.15,V1+.15,EAVE+.3,EAVE+.75,mat='wall')
    s.box(U0+1.2,U1-1.2,V0+1.2,V1-1.2,EAVE+.7,EAVE+.88,mat='roof')
    for u in [U0+3.2+i*(W-6.4)/6 for i in range(7)]:
     s.box(u-.38,u+.38,V1,V1+.24,0,EAVE,mat='wall'); s.box(u-.5,u+.5,V1,V1+.3,10.35,10.75,mat='trim')
    for t in [.12,.28,.72,.88]: s.win(F,t,.62,7.35,7.95,'disc')
    for uu in (CU-2.9,CU+2.9): s.box(uu-.35,uu+.35,V1+.7,V1+3.5,0,3.6,mat='wall')
    s.box(CU-2.2,CU+2.2,V1+.7,V1+1.05,6.35,6.95,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.0m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
