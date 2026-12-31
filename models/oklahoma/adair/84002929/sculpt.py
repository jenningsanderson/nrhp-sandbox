#!/usr/bin/env python3
"""Buffington Hotel (84002929), Main St., Westville.
Evidence: Section 7 + 2 photos viewed: ca.1910 two-story red brick Plains Commercial hotel, corner (SE) detailing repeated south+east, corbelled corner pilaster above parapet, two 2nd-story pilasters with corbelled stops outlining corner section, window arcading/brick relieving arches in entablature, continuous stone lintels, 8 bays south 2nd story / 5 bays east, 1st floor 5 round-arched bays south / 3 east connected by relieving arches, cutaway SE corner filled plate glass, 3 entrances south 1 west, north attached 1-story concrete block (not modelled). Frame u ENE, south front=-v, east end=+u.
MATCH: named candidate score 58.1 dist 6.9m name-sim 1.00, margin 33.1; 24.3x12.0m. Opera Block footprint (23.5) rejected here - it is the neighbouring ref 84002934. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 10.7deg, u -9.7..14.5m, v -7.2..4.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002929"; NAME='Buffington Hotel'; GERS="440a6eed-79a7-4a5d-942e-0110a1e2dbc9"
ANG=10.7; EAVE=7.8; TOTAL=8.7
U0=-9.66; U1=14.49; V0=-7.24; V1=4.84
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-94.56833904,35.99367476)
FOOTPRINTS=[{'gersId': '440a6eed-79a7-4a5d-942e-0110a1e2dbc9', 'version': 2, 'outline': [[-94.5684543, 35.9937012], [-94.568429, 35.9935943], [-94.5681661, 35.9936351], [-94.5681915, 35.993742], [-94.5684543, 35.9937012]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000051f1248e61a457c07bffd59931ff41404546072461a457c0fafe17192eff4140898c58d55ca457c02f54596f2fff41405f97e13f5da457c0b05417f032ff414051f1248e61a457c07bffd59931ff4140",-94.56833904,35.99367476)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.2,EAVE+0.05,mat='roof')
    for i in range(8): s.win(Bk,(i+0.5)/8,1.15,4.7,7.1)
    for i in range(5): s.win(Rt,(i+0.5)/5,1.15,4.7,7.1)
    for i in range(5): s.win(Bk,(i+0.5)/5,1.7,0.5,3.7,'arch')
    for i in range(3): s.win(Rt,(i+0.5)/3,1.7,0.5,3.7,'arch')
    s.win(Bk,0.9,1.5,0.15,3.4,'door'); s.win(Lf,0.5,1.4,0.15,3.4,'door')
    for t in (0.25,0.5,0.75): s.win(F,t,1.1,4.7,7.0)
    s.box(U1-0.55,U1+0.35,V0-0.35,V0+0.55,0,8.7,mat='wall')  # corbelled corner pilaster above parapet
    s.box(U1-6.2,U1-5.5,V0-0.3,V0+0.4,3.9,8.3,mat='wall'); s.box(U1-0.4,U1+0.3,V0+4.6,V0+5.3,3.9,8.3,mat='wall')
    s.band(U0,U1,V0,V1,7.35,7.8,mat='trim',off=0.1); s.band(U0,U1,V0,V1,3.95,4.25,mat='trim',off=0.08)
    for i in range(6): s.win(Bk,0.68+i*0.055,0.55,7.85,8.35,'arch')  # entablature arcading, corner section
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.7m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
