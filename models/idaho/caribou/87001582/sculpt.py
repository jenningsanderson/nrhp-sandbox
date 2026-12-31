#!/usr/bin/env python3
"""Caribou County Courthouse (87001582), 159 S. Main, Soda Springs, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1919 detached two-story Neoclassical courthouse on raised basement, long rectangle, nine-bay front with centred entrance, corner bays slightly outset with stepped-up roofline, buff pressed-brick veneer, flat roof, concrete foundation, outset brick pilasters with molded capitals, white pressed-metal denticulated cornice/capitals/watercourse, pediment on brackets over entrance, round-arched second-story corner windows, other windows rectangular. Photos viewed from west (full + entry detail).
MATCH: Chosen 80f06c29 v1 name-sim 1.00 'Caribou County Courthouse' area692.2m2 20.3x37m at NRHP point, exact-name identity. Rejected senior-center and distant candidates.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 37.0m at 90deg, v depth 20.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001582"; NAME='Caribou County Courthouse'; GERS="80f06c29-668e-417c-8bf5-f90bb420ec72"
ANG=90; EAVE=9.3; TOTAL=10.4; W=37.0; D=20.3
WALL=[0.74, 0.6, 0.44, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92, 0.9, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-111.603294425,42.6556628)
FOOTPRINTS=[
 {'gersId': '80f06c29-668e-417c-8bf5-f90bb420ec72', 'version': 1, 'outline': [[-111.6034123, 42.6557259], [-111.6034173, 42.6554349], [-111.6031743, 42.6554329], [-111.6031693, 42.6557239], [-111.6032283, 42.6557244], [-111.6032273, 42.6557669], [-111.6033633, 42.655768], [-111.6033633, 42.6557255], [-111.6034123, 42.6557259]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000044a09f4e9ee65bc0f1d187d3ee534540cd5598639ee65bc01a14724ae55345406a1261689ae65bc0791cab39e5534540e15c68539ae65bc050dac0c2ee5345406321df4a9be65bc03898f2c6ee5345407b63ad469be65bc050a6762bf0534540d3461a819de65bc0b5e1b034f0534540d3461a819de65bc09ed32cd0ee53454044a09f4e9ee65bc0f1d187d3ee534540",-111.603294425,42.6556628)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.2,W2+0.2,-D2-0.2,D2+0.2,EAVE,TOTAL-0.45,mat='wall')
    for u in (-W2+2.1,W2-2.1): s.box(u-2.3,u+2.3,D2-0.35,D2+0.25,0,TOTAL,mat='wall')
    s.band(-W2,W2,-D2,D2,0,1.5,mat='accent',off=0.08)
    F=((-W2,D2),(W2,D2))
    for i in range(9):
     u=-16+i*4.0
     if i!=4: s.win(F,(u+W2)/W,1.9,2.5,5.4)
     kind='arch' if i in (0,8) else 'rect'
     s.win(F,(u+W2)/W,1.9,6.1,8.7,kind)
    s.win(F,0.5,2.2,1.5,5.0,'door')
    for t in (0.25,0.5,0.75):
     s.win(((-W2,D2),(-W2,-D2)),t,1.7,2.6,5.3); s.win(((-W2,D2),(-W2,-D2)),t,1.7,6.1,8.6)
     s.win(((W2,-D2),(W2,D2)),t,1.7,2.6,5.3); s.win(((W2,-D2),(W2,D2)),t,1.7,6.1,8.6)
    for i in range(10):
     u=-18+i*4.0; s.box(u-0.28,u+0.28,D2,D2+0.24,1.5,EAVE,mat='wall')
    s.band(-W2,W2,-D2,D2,8.75,9.3,mat='trim',off=0.2)
    s.band(-W2,W2,-D2,D2,1.5,1.78,mat='trim',off=0.14)
    s.prism([(-2.5,D2+0.75),(2.5,D2+0.75),(0,D2+0.75)],5.15,6.05,mat='trim')
    s.steps(F,0.5,w=4.2,top=1.5,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.3m/total 10.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
