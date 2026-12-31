#!/usr/bin/env python3
"""First National Bank and Trust Company Building (79002003), 300 W. 6th St., Perry.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1902 First National Bank, Italian Mannerist pressed brick/sandstone, white-stone horseshoe window bordered red brick on west front, narrow door on wooden columns with pediment, two double upper front windows, five double windows + door/three large windows on south side, turret-like roof structures, white stone corner piers. Photos SW/W viewed.
MATCH: score90 point-in but footprint 1305m2 merged downtown block 52.9x28.6; bank block modelled at SW/west-front portion offset from anchor, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.5m at 90deg, v depth 18m, front facade at +v, centre offset (-25,3)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79002003"; NAME="First National Bank and Trust Company Building"; GERS="61d7aa3c-ee18-48f8-99ab-0dd2da9165a1"
ANG=90; EAVE=7.4; TOTAL=8.6; W=10.5; D=18; OU=-25; OV=3
WALL=[0.43, 0.20, 0.16, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-97.2854755,36.28646249)
FOOTPRINTS=[{'gersId': '61d7aa3c-ee18-48f8-99ab-0dd2da9165a1', 'version': 4, 'outline': [[-97.2856154, 36.2861677], [-97.2852972, 36.2861687], [-97.2852989, 36.2865129], [-97.285413, 36.2865125], [-97.2854137, 36.2866469], [-97.2855747, 36.2866464], [-97.285574, 36.2865225], [-97.2856171, 36.2865223], [-97.2856154, 36.2861677]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f98ed085475258c0f555a824a1244240fce82f4f425258c0c5d10b2da12442406d455156425258c0e9b06774ac2442409c36e334445258c096b20c71ac24424025d5d237445258c0f97f7ad8b024424029441bdb465258c011c248d4b0244240a0a52bd8465258c0b988efc4ac2442406aebf18c475258c0900942c3ac244240f98ed085475258c0f555a824a1244240",-97.2854755,36.28646249)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.45,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.35,EAVE+0.05,mat='trim',off=0.12)
    # Stage 2: openings/features
    s.win(F,.62,3.7,0.75,4.55,'disc'); s.win(F,.2,1.45,0.15,3.5,'door')
    for t in (.3,.7): s.win(F,t,1.85,4.75,7.25)
    for t in (.14,.32,.5,.68,.86): s.win(Rt,t,1.45,4.7,7.0)
    for t in (.3,.55,.8): s.win(Rt,t,1.6,1.0,3.6)
    s.win(Rt,.1,1.3,0.2,3.1,'door')
    # Stage 3: materials/refinement
    for u in (U0+0.35,U1-0.35): s.box(u-0.62,u+0.62,V1-0.15,V1+0.62,0,8.45,mat='trim')
    s.column(OU-3.1,V1+0.75,0.2,3.55,0.14); s.column(OU-1.7,V1+0.75,0.2,3.55,0.14)
    s.pyramid(OU-2.4,V1+0.45,1.25,0.75,3.55,4.25)
    s.cyl(U0+0.9,V1-0.9,1.05,EAVE,TOTAL-0.7); s.cyl(U1-0.9,V1-0.9,1.05,EAVE,TOTAL-0.7); s.cone(U0+0.9,V1-0.9,1.3,TOTAL-0.7,TOTAL); s.cone(U1-0.9,V1-0.9,1.3,TOTAL-0.7,TOTAL)
    # Stage 5 fix: turret-like roof structures with conical caps, white stone
    # corner piers (above), larger horseshoe window, pedimented door frame.
    s.box(U0+0.55,U0+2.85,V1,V1+0.42,3.55,4.05,mat='trim')
    s.pyramid(U0+1.7,V1+0.2,1.35,0.45,4.05,4.65,mat='trim')
    s.band(U0,U1,V0,V1,4.45,4.8,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.6m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
