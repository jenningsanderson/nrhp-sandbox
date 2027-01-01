#!/usr/bin/env python3
"""Briggs, Eugene S., Auditorium (100001590), , Enid.
Evidence: 1957-58 Modern Movement auditorium: lobby/auditorium/stage-house blocks, buff brick curtain walls in tactile patterns, zigzag side walls, red-brick lobby with zigzag folded canopy over glass entry, tall stage house. Photos viewed (south lobby, aerial).
MATCH: named Eugene S. Briggs Auditorium, score 108.3 point-in, 1535m2; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (56.9m at -90.5deg), v depth 33.7m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001590"; NAME='Briggs, Eugene S., Auditorium'; GERS="b0cf9054-2363-437a-98fe-25cbd8beb601"
ANG=-90.48; EAVE=11.0; TOTAL=13.5; W=56.9; D=33.7
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.45, 0.24, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-97.84310925, 36.39615081666667)
FOOTPRINTS=[{'gersId': "b0cf9054-2363-437a-98fe-25cbd8beb601", 'version': 2, 'outline': [[-97.8430781, 36.3963037], [-97.8432963, 36.396305], [-97.8432974, 36.3961835], [-97.8433086, 36.3961836], [-97.843309, 36.3961422], [-97.8432532, 36.3961418], [-97.8432563, 36.3958515], [-97.8432568, 36.3957978], [-97.8431396, 36.395797], [-97.8429771, 36.3957959], [-97.8429729, 36.3961863], [-97.842933, 36.396186], [-97.8429318, 36.3963022], [-97.8429469, 36.3963023], [-97.8429468, 36.3963105], [-97.8429916, 36.3963108], [-97.8430355, 36.3963111], [-97.8430356, 36.3963035], [-97.8430781, 36.3963037]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000053ded8fdf47558c053646314ba3242409f550b91f87558c0e21e4b1fba3242405173a895f87558c07fdb1324b6324240e05ba2c4f87558c0149bea24b63242400adb4fc6f87558c062c8a0c9b4324240d50f45dcf77558c00fca45c6b432424057a945e9f77558c049490f43ab3242404c885eebf77558c0146a9780a93242409afdcbfff57558c06e6de179a9324240b9f13856f37558c00932a770a9324240843a9b44f37558c0c6cf903bb632424007ee409df27558c008910c39b63242408a703898f27558c09b2ace07ba324240eff08dd7f27558c030eaa408ba324240259122d7f27558c0dc476e4dba32424060330a93f37558c09b86f24fba3242407d772b4bf47558c059c57652ba32424047d7964bf47558c02ae5b512ba32424053ded8fdf47558c053646314ba324240",-97.84310925,36.39615081666667)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,9.0)
    s.walls(u1-16,u1,v0,v1,0,EAVE)  # stage house end
    s.box(u0,u1,v0,v1,9.0,9.4,mat='roof')
    s.box(u1-16,u1,v0,v1,EAVE,EAVE+0.4,mat='roof')
    # Stage 2: openings/features
    s.win(Lf,0.35,4.5,0.4,3.6,'rect')
    s.win(Lf,0.5,4.5,0.4,3.6,'rect')
    s.win(Lf,0.65,4.5,0.4,3.6,'rect')
    s.win(Lf,0.5,2.2,0.2,3.4,'door')
    s.win(F,0.2,1.2,3.0,7.5,'rect')
    s.win(F,0.4,1.2,3.0,7.5,'rect')
    s.win(F,0.6,1.2,3.0,7.5,'rect')
    s.win(F,0.8,1.2,3.0,7.5,'rect')
    s.win(Bk,0.2,1.2,3.0,7.5,'rect')
    s.win(Bk,0.4,1.2,3.0,7.5,'rect')
    s.win(Bk,0.6,1.2,3.0,7.5,'rect')
    s.win(Bk,0.8,1.2,3.0,7.5,'rect')
    # Stage 3: materials/refinement
    for i in range(7): s.box(u0-2.6,u0-0.2,v0+2+i*4.6,v0+5.4+i*4.6,3.9,4.25,mat='accent')  # zigzag canopy slabs (lobby south end)
    s.band(u0,u1,v0,v1,8.6,9.0,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.5m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
