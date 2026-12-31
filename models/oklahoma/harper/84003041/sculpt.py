#!/usr/bin/env python3
"""Harper County Courthouse (84003041), Elm, Maple, 1st, and 2nd Sts. SE, Buffalo.
Evidence read/viewed: 1927 three-story red-brick Plains Commercial courthouse 75x50 ft, wide concrete banding above first level, concrete entablature, paired Ionic pilasters bracketing central second/third windows, brick partial attic, centered recessed entrance with broken pediment on scrolled brackets and carved escutcheon; photo shows flat parapet, regular bays, flagpole.
MATCH: point-in-footprint named 'Harper County Court', score 112.1, area 485 m2, 22.3x22.4 m vs nomination 22.9x15.2 m (merged/annex depth); sheriff candidate adjacent rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.3m at -89.9deg, v depth 22.4m, centre offset (1.32,-3.84) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003041"; NAME="Harper County Courthouse"; GERS="25586311-443a-4409-9629-b9341f20f3ec"
ANG=-89.9; EAVE=10.2; TOTAL=11.6; W=22.3; D=22.4; CU=1.32; CV=-3.84
WALL=[0.42, 0.16, 0.11, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-99.62857639,36.83294494)
FOOTPRINTS=[
 {'gersId': '25586311-443a-4409-9629-b9341f20f3ec', 'version': 2, 'outline': [[-99.628512, 36.8330341], [-99.6286637, 36.8330339], [-99.6287455, 36.8330338], [-99.6287451, 36.8328319], [-99.6285109, 36.8328321], [-99.628511, 36.8328767], [-99.6284936, 36.8328767], [-99.6284938, 36.8329927], [-99.6285119, 36.8329926], [-99.628512, 36.8330341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000003049658a39e858c0f5f983dca06a4240acebab063ce858c0cb7ad6daa06a42407500c45d3de858c037bbffd9a06a42404c81165c3de858c064c8563c9a6a42407d2bc88539e858c08d47043e9a6a4240488b338639e858c0da0c26b49b6a4240b36f383d39e858c0da0c26b49b6a4240482f0f3e39e858c043273a819f6a424066e9f98939e858c0ae6763809f6a42403049658a39e858c0f5f983dca06a4240",-99.62857639,36.83294494)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.3,mat='roof')
    s.box(CU-5,CU+5,CV-3,CV+3,EAVE,EAVE+1.15,mat='wall')
    for t in [.14,.30,.50,.70,.86]:
     for h0,h1 in ((1.0,2.9),(4.2,6.4),(7.5,9.6)): s.win(F,t,1.05,h0,h1); s.win(Bk,t,1.05,h0,h1)
    s.win(F,.5,1.7,.15,3.2,'door')
    for seg in (Lf,Rt):
     for t in [.18,.38,.62,.82]:
      for h0,h1 in ((1.0,2.9),(4.2,6.4),(7.5,9.6)): s.win(seg,t,1.0,h0,h1)
    s.band(U0,U1,V0,V1,3.35,3.85,mat='trim',off=.09)
    s.band(U0,U1,V0,V1,9.85,10.25,mat='trim',off=.1)
    for u in (CU-1.7,CU+1.7): s.column(u,V1+.18,4.0,9.8,.22)
    s.box(CU-1.5,CU+1.5,V1,V1+.75,3.35,3.65,mat='trim')
    s.column(CU,CV,11.3,14.6,.05,mat='trim')
    s.steps(F,.5,w=3.0,top=.45,n=3)
    # stage-5 fix: flat parapet cap, Ionic pilasters, broken pediment+escutcheon, deeper brick
    s.box(U0-.15,U1+.15,V0-.15,V1+.15,EAVE+.25,EAVE+.65,mat='wall')
    s.box(U0+1,U1-1,V0+1,V1-1,EAVE+.6,EAVE+.78,mat='roof')
    for u in (CU-2.5,CU-1.15,CU+1.15,CU+2.5):
     s.column(u,V1+.3,3.9,9.85,.3); s.box(u-.42,u+.42,V1+.05,V1+.5,9.7,10.05,mat='trim')
    s.box(CU-2.1,CU-.35,V1,V1+.9,3.6,4.15,mat='trim'); s.box(CU+.35,CU+2.1,V1,V1+.9,3.6,4.15,mat='trim')
    s.win(F,.5,.85,4.35,5.25,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 11.6m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
