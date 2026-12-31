#!/usr/bin/env python3
"""Municipal Courtroon and Jail, Old (00000379), 405 Pine St. at Railroad Ave., Sumrall.
Evidence: 1907 two-story white-painted brick jail/courtroom; hip roof; front long facade with external double stair to centered upper courtroom door, centered lower jail door, two tall upper windows and two small barred lower windows; short ends one tall upper + two lower windows; rear four tall upper + four lower barred windows; 13-inch solid brick walls, steel doors/bars. Photos 1-6 viewed.
MATCH: Point-in-footprint score 90.0; 7.1x12.1m two-story block fits. Explicitly reject adjacent named 'Sumrall Municipal Court' (150.4m2, 1 floor, 7.8m west) and Police Department (north) as later municipal buildings, not the 1907 jail.
Frame: u width 12.1m at -90deg, v depth 7.1m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held awaiting independent judge."""
import math, sys
from pathlib import Path
REF="00000379"; NAME='Municipal Courtroon and Jail, Old'; GERS="0e04ab3e-baa4-45d0-843c-9a5086641a9a"
ANG=-90; EAVE=6.8; TOTAL=8.2; W=12.1; D=7.1
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.15, 0.15, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-89.5448900,31.4157212)
FOOTPRINTS=[
 {'gersId': '0e04ab3e-baa4-45d0-843c-9a5086641a9a', 'version': 2, 'outline': [[-89.544851, 31.4156672], [-89.5448546, 31.415777], [-89.544929, 31.4157752], [-89.5449253, 31.4156654], [-89.544851, 31.4156672]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000588cbad6de6256c01805662a696a3f40cf04d4e5de6256c0d26d895c706a3f401669e21de06256c0e47c563e706a3f40d5905d0ee06256c02a14330c696a3f40588cbad6de6256c01805662a696a3f40",-89.5448900,31.4157212)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.2,over=0.35)
    # STAGE2
    for t in (0.18,0.82):
        s.win(F,t,0.95,3.9,6.2); s.win(F,t,0.8,1.0,2.5)
    s.win(F,0.5,1.1,3.55,6.1,'door'); s.win(F,0.5,1.1,0.15,2.5,'door')
    for seg in (Lf,Rt):
        s.win(seg,0.5,0.95,3.9,6.2)
        for t in (0.28,0.72): s.win(seg,t,0.8,1.0,2.5)
    for t in (0.14,0.38,0.62,0.86):
        s.win(Bk,t,0.9,3.9,6.2); s.win(Bk,t,0.8,1.0,2.5)
    # STAGE3
    s.band(-W2,W2,-D2,D2,3.35,3.55,mat='trim',off=0.05)
    s.box(-1.1,1.1,D2,D2+1.15,3.35,3.55,mat='trim')  # upper landing
    for sgn in (-1,1):  # external double stair, stepped flights
        for i in range(7):
            u0=sgn*(1.1+i*0.62); s.box(min(u0,u0+sgn*0.62),max(u0,u0+sgn*0.62),D2+0.25,D2+1.15,0,3.35-i*0.48,mat='accent')
        s.rail(((sgn*1.1,D2+1.12),(sgn*5.3,D2+1.12)),2.2,3.1,n=7)
    s.chimney(0,0,7.4,8.5,0.55)
    s.steps(F,0.5,w=1.8,top=0.3,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
