#!/usr/bin/env python3
"""Marshall Hall (15000868), , Enid.
Evidence: 1946-50 three-story Collegiate Gothic rusticated-stone hall, T plan, southwest tower with pinnacles, double-height chapel cross-bar with tall stained-glass lancets, pointed-arch entry. Photos viewed (four elevations).
MATCH: nomination coordinates wrong (no candidates); rematched in Overture dump to named 'Marshall Building' 49x30m T-plan footprint on NOC campus, identity confident by name/form. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (49.0m at 179.4deg), v depth 30.4m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000868"; NAME='Marshall Hall'; GERS="845a9835-b90c-4cb5-b1d6-944f37a76819"
ANG=179.36; EAVE=13.5; TOTAL=22.0; W=49.0; D=30.4
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.45, 0.55, 0.62, 1]; TEXTURE="stone"
ANCHOR=(-97.84460766666666, 36.39740350833333)
FOOTPRINTS=[{'gersId': "845a9835-b90c-4cb5-b1d6-944f37a76819", 'version': 2, 'outline': [[-97.8444969, 36.3975084], [-97.8449175, 36.3975121], [-97.8449182, 36.3974554], [-97.8449195, 36.3973601], [-97.8446242, 36.3973576], [-97.8445824, 36.3973572], [-97.8445829, 36.3973198], [-97.844505, 36.3973192], [-97.8445056, 36.3972762], [-97.8443736, 36.397275], [-97.8443698, 36.39755], [-97.8444964, 36.3975511], [-97.8444969, 36.3975084]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b2c4b93c0c7658c051f1248ee13242405b94d920137658c0d4a12eade1324240e432c923137658c02e4f8cd1df3242402c103d29137658c01e1e1db2dc324240401aa9520e7658c09568249ddc324240bdb156a30d7658c0426ac999dc324240b2906fa50d7658c0d1860d60db324240be13b35e0c7658c05409055bdb3242407d5237610c7658c0553d4ff2d9324240c56691370a7658c05b423ee8d9324240b92ea1270a7658c02d431cebe2324240bee5a03a0c7658c0927e56f4e2324240b2c4b93c0c7658c051f1248ee1324240",-97.84460766666666,36.39740350833333)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,17.5,axis='u')
    s.walls(u0+4,u0+13,v0-1,v0+8,0,19.5)  # tower
    s.pyramid(u0+8.5,v0+3.5,4.8,4.8,19.5,22.0)
    # Stage 2: openings/features
    s.win(F,0.3,1.8,4.5,11.5,'gothic')
    s.win(F,0.45,1.8,4.5,11.5,'gothic')
    s.win(F,0.6,1.8,4.5,11.5,'gothic')
    s.win(F,0.75,1.8,4.5,11.5,'gothic')
    s.win(F,0.9,1.8,4.5,11.5,'gothic')
    s.win(F,0.3,1.6,1.2,3.4,'rect')
    s.win(F,0.45,1.6,1.2,3.4,'rect')
    s.win(F,0.6,1.6,1.2,3.4,'rect')
    s.win(F,0.75,1.6,1.2,3.4,'rect')
    s.win(F,0.9,1.6,1.2,3.4,'rect')
    s.win(Bk,0.25,1.8,4.5,11.5,'gothic')
    s.win(Bk,0.45,1.8,4.5,11.5,'gothic')
    s.win(Bk,0.65,1.8,4.5,11.5,'gothic')
    s.win(Bk,0.85,1.8,4.5,11.5,'gothic')
    s.win(Lf,0.5,2.4,0.2,4.2,'door')
    s.win(Rt,0.3,1.7,4.5,11.0,'gothic')
    s.win(Rt,0.5,1.7,4.5,11.0,'gothic')
    s.win(Rt,0.7,1.7,4.5,11.0,'gothic')
    # Stage 3: materials/refinement
    for du,dv in ((-4,-4),(4,-4),(-4,4),(4,4)): s.cone(u0+8.5+du,v0+3.5+dv,0.45,19.2,21.2,mat='trim',seg=6)  # pinnacles
    s.band(u0,u1,v0,v1,12.9,13.5,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 22.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
