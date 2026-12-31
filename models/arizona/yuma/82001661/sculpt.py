#!/usr/bin/env python3
"""Yuma County Courthouse (82001661), 168 S. 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Two-and-a-half-story eclectic courthouse, T-shaped plan 116ft wide x 102ft deep, front in three elements: taller slightly projecting frontispiece and two lower side wings, central mass three bays divided by colossal pilasters supporting entablature surmounted by five semicircular-topped windows, other frontispiece windows rectangular, arched entry, terrazzo walls with articulated joints and quoins. Photo: palm-lined front, arched upper windows.
MATCH: point-in-footprint with name similarity; footprint T-plan 33x43m matches documented size, modelled frontispiece plus side wings. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 42.9m at -90.0deg, v depth 32.9m, front facade at +v (front E). Modelled main mass u -5.4..11.7, v -2.1..12.4; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Total modelled width scaled to documented 116 ft (35.36 m); wings raised and given three bays per floor, articulated joint bands, and alternating quoin blocks at frontispiece/wing corners.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001661"; NAME="Yuma County Courthouse"; GERS="3759d24c-13f6-40e7-9172-be4f69162b8b"
ANG=-89.96; EAVE=8.2; TOTAL=11.0; W=42.87; D=32.88
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.55, 0.48, 0.42, 1]; ACCENT=[0.42, 0.36, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-114.62253667,32.72394030)
U0,U1,V0,V1=-4.21,10.52,-2.08,12.39  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': '3759d24c-13f6-40e7-9172-be4f69162b8b', 'version': 2, 'outline': [[-114.622452, 32.7241057], [-114.6225766, 32.7241056], [-114.6225765, 32.7240544], [-114.6225335, 32.7240544], [-114.6225335, 32.7240326], [-114.6226579, 32.7240325], [-114.6226578, 32.723966], [-114.6226065, 32.723966], [-114.6226065, 32.7239354], [-114.622752, 32.7239353], [-114.6227519, 32.723808], [-114.6226006, 32.7238081], [-114.6226005, 32.7237178], [-114.6225124, 32.7237178], [-114.6224256, 32.7237179], [-114.6224257, 32.7238121], [-114.6224008, 32.7238122], [-114.6224009, 32.7239357], [-114.6224213, 32.7239357], [-114.6224214, 32.7240316], [-114.6224887, 32.7240315], [-114.6224888, 32.7240552], [-114.622452, 32.7240553], [-114.622452, 32.7241057]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000180000001bd5e940d6a75cc0712cde7eaf5c40405010864bd8a75cc0dc6c077eaf5c404085b01a4bd8a75cc0304388d0ad5c404086cabf96d7a75cc0304388d0ad5c404086cabf96d7a75cc0721ea919ad5c4040254685a0d9a75cc0dd5ed218ad5c40405be619a0d9a75cc03db5faeaaa5c4040bbf1eec8d8a75cc03db5faeaaa5c4040bbf1eec8d8a75cc056b549eaa95c40403161342bdba75cc0c1f572e9a95c40406601c92adba75cc0a54a94bda55c404014de2fb0d8a75cc03a0a6bbea55c40404a7ec4afd8a75cc03c44edc8a25c4040b0d63f3ed7a75cc03c44edc8a25c40405d0c2fd2d5a75cc0d003c4c9a25c4040276c9ad2d5a75cc07cf9f8dfa55c404045402a6ad5a75cc010b9cfe0a55c404010a0956ad5a75cc014f4cdeca95c40405df525c0d5a75cc014f4cdeca95c4040275591c0d5a75cc0a2a24511ad5c40404b28d8dad6a75cc00de36e10ad5c4040158843dbd6a75cc0d73f3ed7ad5c40401bd5e940d6a75cc06cff14d8ad5c40401bd5e940d6a75cc0712cde7eaf5c4040",-114.62253667,32.72394030)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,9.2)
    s.box(U0,U1,V0,V1,9.08,9.2,mat='roof'); s.band(U0,U1,V0,V1,9.2,10.2,mat='wall',off=0.04)
    for a0,a1 in ((-14.52,-3.36),(9.67,20.84)):  # side wings, total width 116 ft
        s.walls(a0,a1,-17.54,10.08,0,7.8)
        s.box(a0,a1,-17.54,10.08,7.68,7.8,mat='roof')
        s.band(a0,a1,-17.54,10.08,7.8,8.6,mat='wall',off=0.04)
        for t in (0.2,0.5,0.8):
            s.win(((a0,10.08),(a1,10.08)),t,1.1,1.5,4.0,'rect')
            s.win(((a0,10.08),(a1,10.08)),t,1.1,4.9,7.1,'rect')
        s.band(a0,a1,-17.54,10.08,4.35,4.55,mat='trim',off=0.07)  # articulated joint band
        s.band(a0,a1,-17.54,10.08,7.45,7.65,mat='trim',off=0.07)
    for t in (0.22,0.5,0.78): s.win(((U0,V1),(U1,V1)),t,1.15,1.6,4.2,'rect')
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((U0,V1),(U1,V1)),t,1.0,7.6,9.4,'arch')
    s.win(((U0,V1),(U1,V1)),0.5,1.9,0.15,3.6,'arch')
    for t in (0.25,0.5,0.75):
        s.win(((-14.52,-17.54),(-14.52,10.08)),t,1.0,4.9,7.1,'rect')
        s.win(((20.84,10.08),(20.84,-17.54)),t,1.0,4.9,7.1,'rect')
    for t in (0.04,0.37,0.63,0.96):
        u=U0+(U1-U0)*t; s.box(u-0.28,u+0.28,V1,V1+0.22,0,7.35,mat='trim')  # pilasters
    s.box(U0-0.3,U1+0.3,V1-0.1,V1+0.35,7.35,7.85,mat='trim')  # entablature
    for u in (U0+0.25,U1-0.25,-14.27,20.59):  # quoins, alternating blocks
        for i in range(6):
            w=0.62 if i%2==0 else 0.42
            s.box(u-w/2,u+w/2,(V1 if abs(u)<12 else 10.08),(V1 if abs(u)<12 else 10.08)+0.16,0.4+i*1.15,1.15+i*1.15,mat='trim')
    s.band(U0,U1,V0,V1,9.85,10.2,mat='trim',off=0.1)
    s.steps(((U0,V1),(U1,V1)),0.5,w=3.4,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.0m from nomination form, story count and photo proportion; Overture height 12.545600891113281 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
