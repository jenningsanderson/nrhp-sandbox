#!/usr/bin/env python3
"""Casa Grande Woman's Club Building (79000425), 407 N. Sacaton St., Casa Grande.
Evidence: 1924 plain Pueblo-style local cobble-stone Woman's Club, roughly rectangular, main meeting-room/stage block towers over front wing, three-bay facade covered central porch concrete lintel two glass doors (inventory: three glass doors), flat-arch 12-light windows, flat roof low parapet, chimney near south corner, 20ft meeting ceiling, front porch ~11.5x17.5ft.
MATCH: nearest 7.3m score 32.7 margin 16.8; 240m2 vs documented 3515sqft; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -31.2deg, modelled rect fractions (0.02, 0.98, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="79000425"; NAME="Casa Grande Woman's Club Building"; GERS="61c9b9d1-a5f5-4c59-ad84-2593f5ab2d02"
ANG=-31.23; EAVE=4.4; TOTAL=7.0
WALL=[0.6, 0.52, 0.43, 1]; ROOF=[0.45, 0.38, 0.31, 1]; ACCENT=[0.3, 0.38, 0.42, 1]; TEXTURE="stone"
ANCHOR=(-111.75497175,32.87938298)
FOOTPRINTS=[{'gersId': '61c9b9d1-a5f5-4c59-ad84-2593f5ab2d02', 'version': 1, 'outline': [[-111.755005, 32.8794285], [-111.755033, 32.8794429], [-111.7550871, 32.8793685], [-111.7548878, 32.8792663], [-111.7548249, 32.8793528], [-111.7549927, 32.8794389], [-111.755005, 32.8794285]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000041d47d0052f05bc0ce55f31c91704040a699ee7552f05bc08619bf95917040406a08d85853f05bc0f850a2258f7040409049eb1450f05bc0ca7c51cc8b70404037ed180d4ff05bc0b1d2eea18e70404000cee6cc51f05bc0442a31749170404041d47d0052f05bc0ce55f31c91704040",-111.75497175,32.87938298)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-8.39, 13.47, -6.96, 4.27)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: three glass doors, 12-light muntin grids, true flat roofs
    # with parapet walls; side openings restricted to the tall meeting block.
    ym=cy+1.0
    s.walls(a,b,c,ym,0,6.7); s.walls(a,b,ym,d,0,EAVE)
    s.box(a+0.25,b-0.25,c+0.25,ym-0.25,6.55,6.72,mat='roof')
    s.box(a+0.25,b-0.25,ym+0.25,d-0.25,EAVE-0.15,EAVE+0.02,mat='roof')
    s.walls(a,b,c,ym,6.45,7.0,mat='wall'); s.walls(a,b,ym,d,4.18,4.68,mat='wall')
    for t in (0.40,0.50,0.60): s.win(F,t,1.15,0.15,3.1,'door')  # three glass doors
    for t in (0.16,0.84): s.win(F,t,2.0,1.15,3.35)
    for t in (0.30,0.62):
        s.win(((a,ym),(a,c)),t,1.7,1.5,4.9); s.win(((b,c),(b,ym)),t,1.7,1.5,4.9)
        s.win(((b,c),(a,c)),t,1.7,1.8,5.2)
    # 12-light grids (3x4) over front windows
    for t in (0.16,0.84):
        u=a+(b-a)*t
        for du in (-0.33,0.33): s.box(u+du-0.035,u+du+0.035,d-0.02,d+0.07,1.15,3.35,mat='trim')
        for h in (1.70,2.25,2.80): s.box(u-1.0,u+1.0,d-0.02,d+0.07,h-0.035,h+0.035,mat='trim')
    # covered porch: flat slab, concrete lintel beam, stone piers
    s.box(cx-2.7,cx+2.7,d-0.1,d+2.0,3.5,3.78,mat='roof')
    s.box(cx-2.7,cx+2.7,d+1.72,d+2.02,3.08,3.52,mat='trim')
    for u in (cx-2.45,cx+2.45): s.box(u-0.32,u+0.32,d+1.55,d+2.0,0,3.12,mat='wall')
    s.chimney(b-1.4,c+1.6,6.4,8.0,0.85,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.0m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
