#!/usr/bin/env python3
"""Williams, Robert Lee, Public Library (88001375), Fourth and Beech Sts., Durant.
Evidence read/viewed: 1936 WPA Robert Lee Williams Public Library single-story L-shaped 82x52 ft with 25x27 ft extension, native limestone blocks + buff brick rear, flat roof parapets, singly placed metal casement windows to ceiling height, decorative frieze above windows, pilasters between windows/beside front entry, Art Deco; photos show long limestone front, tall narrow windows, central entry.
MATCH: score 35.6 dist 4.4 m footprint 819 m2 35.5x28.5 m larger than nomination L (approx 460 m2) merged/extension; footprint complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 35.5m at -16.5deg, v depth 28.5m, centre offset (0.4,1.59) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001375"; NAME="Williams, Robert Lee, Public Library"; GERS="0ba0d622-1536-471f-b409-988496dce521"
ANG=-16.5; EAVE=4.9; TOTAL=5.7; W=35.5; D=28.5; CU=0.4; CV=1.59
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="stone"
ANCHOR=(-96.37881902,33.99339044)
FOOTPRINTS=[
 {'gersId': '0ba0d622-1536-471f-b409-988496dce521', 'version': 2, 'outline': [[-96.3786976, 33.9935098], [-96.3789499, 33.9935721], [-96.3790238, 33.9933665], [-96.3789461, 33.9933474], [-96.378961, 33.9933061], [-96.3788362, 33.9932752], [-96.3788163, 33.9933304], [-96.3786503, 33.9932894], [-96.3785964, 33.9934394], [-96.3787126, 33.9934681], [-96.3786976, 33.9935098]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b7c4db943c1858c0b4a041542bff4040a3d414b7401858c0e9dbdd5e2dff4040f6590aed411858c093382ba226ff4040979c24a7401858c08748f20126ff4040685da3e5401858c06a357fa724ff40409e6230da3e1858c0c4f649a423ff404045ecb8863e1858c0b10f577325ff4040b8c777ce3b1858c0533b681b24ff4040891865ec3a1858c068c7b20529ff404052e5c5d33c1858c0448f73f629ff4040b7c4db943c1858c0b4a041542bff4040",-96.37881902,33.99339044)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.3,mat='roof')
    for t in [.09,.20,.31,.69,.80,.91]: s.win(F,t,1.05,1.15,4.15)
    s.win(F,.5,1.7,.15,3.6,'door')
    for seg in (Lf,Rt):
     for t in [.22,.45,.68,.88]: s.win(seg,t,1.0,1.15,4.1)
    for t in [.18,.4,.62,.84]: s.win(Bk,t,1.0,1.15,4.1)
    s.band(U0,U1,V0,V1,4.35,4.85,mat='trim',off=.09)
    for u in [U0+2+i*(W-4)/7 for i in range(8)]: s.box(u-.28,u+.28,V1,V1+.18,0,EAVE,mat='trim')
    s.steps(F,.5,w=3.0,top=.4,n=3)
    # stage-5 fix: flat parapet cap, ceiling casements, frieze, pilasters
    s.box(U0-.15,U1+.15,V0-.15,V1+.15,EAVE+.25,EAVE+.62,mat='wall')
    s.box(U0+1.1,U1-1.1,V0+1.1,V1-1.1,EAVE+.58,EAVE+.75,mat='roof')
    for t in [.09,.20,.31,.69,.80,.91]: s.win(F,t,1.3,.95,4.45)
    s.box(U0+.5,U1-.5,V1,V1+.24,4.42,4.92,mat='accent')
    for u in [U0+1.6+i*(W-3.2)/8 for i in range(9)]:
     s.box(u-.38,u+.38,V1,V1+.28,0,EAVE+.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 5.7m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
