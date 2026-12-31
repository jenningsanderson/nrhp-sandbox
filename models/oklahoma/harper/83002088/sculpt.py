#!/usr/bin/env python3
"""Monhollow Artificial Stone House (83002088), Off US 183, Buffalo.
Evidence read/viewed: 1911 one-story pressed concrete-block farmhouse, approx 50x40 ft, octagon appearance from angled front corners, hipped roof with flat top (central chimney removed), mansard-like porch roof wrapping all but back, grooved concrete columns on square plinths, rough-cut quoining, oval-light entries, enclosed south rear kitchen with small gable/chimney, metal carport south rear; photos show wide wraparound porch, pale block walls.
MATCH: nearest 7.7 m, score 32.3, footprint 27.7x9.6 m long/narrow incl porch+carport vs house 15.2x12.2 m; assumptive, complex footprint; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27.7m at 270.0deg, v depth 9.6m, centre offset (0.0,0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002088"; NAME="Monhollow Artificial Stone House"; GERS="b0bf6dd0-6b43-4ed2-a550-7a0d3616fd4f"
ANG=270.0; EAVE=3.6; TOTAL=6.0; W=27.7; D=9.6; CU=0.0; CV=0.0
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.55, 0.5, 0.44, 1]; TEXTURE="stone"
ANCHOR=(-99.62819425,36.8261088)
FOOTPRINTS=[
 {'gersId': 'b0bf6dd0-6b43-4ed2-a550-7a0d3616fd4f', 'version': 2, 'outline': [[-99.6281406, 36.8262339], [-99.6282479, 36.8262339], [-99.6282479, 36.8259837], [-99.6281406, 36.8259837], [-99.6281406, 36.8262339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008c92a17433e858c05bac4d08c2694240f711ae3635e858c05bac4d08c2694240f711ae3635e858c0b94379d5b96942408c92a17433e858c0b94379d5b96942408c92a17433e858c05bac4d08c2694240",-99.62819425,36.8261088)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    HU0,HU1=U0,U0+15.0; s.walls(HU0,HU1,V0,V1,0,EAVE); s.roof_hip(HU0,HU1,V0,V1,EAVE,TOTAL,4.6)
    s.box(U0+16.2,U1,V0+.6,V1-.6,0,2.5,mat='wall'); s.roof_shed_u(U0+16.2,U1,V0+.6,V1-.6,2.9,2.5)
    HF=((HU0,V1),(HU1,V1))
    for t in (.18,.82): s.win(HF,t,1.0,.9,2.7)
    s.win(HF,.5,1.15,.12,2.65,'door')
    for seg in (((HU0,V0),(HU0,V1)),((HU1,V1),(HU1,V0))):
     for t in (.3,.7): s.win(seg,t,.95,.9,2.7)
    s.win(((HU1,V0),(HU0,V0)),.5,1.0,.12,2.5,'door')
    s.box(U0-.7,U0+15.7,V1,V1+1.9,3.05,3.35,mat='roof')
    for u in [U0+.2+i*3.7 for i in range(5)]: s.column(u,V1+1.65,0,3.05,.16)
    for v in (V0+1.2,CV,V1-1.2): s.column(U0-.45,v,0,3.05,.16)
    s.box(U0-.7,U0+.1,V0,V1,3.05,3.35,mat='roof')
    s.chimney(U0+12.6,V0+1.4,3.4,5.2,.6)
    s.steps(((U0,U1 and V1+1.9),(U0+15,V1+1.9)),.5,w=2.4,top=.35,n=2)
    # stage-5 fix: angled octagon corners, grooved columns on plinths, oval-light entries
    s.prism([(U0,V1-1.6),(U0+1.6,V1),(U0,V1)],0,EAVE,mat='wall',cap='roof')
    s.prism([(U0+15,V1),(U0+13.4,V1),(U0+15,V1-1.6)],0,EAVE,mat='wall',cap='roof')
    for u in [U0+.2+i*3.7 for i in range(5)]:
     s.box(u-.42,u+.42,V1+1.25,V1+2.05,0,.75,mat='accent'); s.column(u,V1+1.65,.7,3.1,.24)
    s.win(HF,.5,.62,1.55,2.35,'disc')
    for u in (U0+.8,U0+14.2): s.box(u-.35,u+.35,V1,V1+.2,0,EAVE,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
