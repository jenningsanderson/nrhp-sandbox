#!/usr/bin/env python3
"""Grady County Courthouse (05000131), 326 W. Choctaw Ave., Chickasha.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1934-35 three-story Texas shellstone Art Deco/Classical Revival courthouse, partial above-grade basement, flat roof, fluted pilasters, ornamented cornice, relief panels above doors/windows, central double aluminum glazed doors south, dark three-pane hung windows with stone sills, wide shellstone chimney west side of north elevation. Photos 1-2 viewed (south and southwest).
MATCH: score 90 point-in-footprint but OSM footprint split into three identical 15.5x21.4m parts side by side (cand0/1/3); chosen central GERS, model spans full 46.5m three-part width, footprint_problem complex/split, identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 46.5m, v north depth 21.4m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000131"; NAME="Grady County Courthouse"; GERS="f7105f03-3fe5-42f0-a76f-0d35ebb9481f"
ANG=0; EAVE=13.5; TOTAL=14.2; W=46.5; D=21.4
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.45, 0.45, 0.44, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-97.93568284,35.05261258)
FOOTPRINTS=[
 {'gersId': 'f7105f03-3fe5-42f0-a76f-0d35ebb9481f', 'version': 1, 'outline': [[-97.9357508, 35.0525353], [-97.9355809, 35.0525353], [-97.9355809, 35.0527285], [-97.9357508, 35.0527285], [-97.9357508, 35.0525353]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002ccd5257e37b58c05ab1097ab9864140c910b68ee07b58c05ab1097ab9864140c910b68ee07b58c09888b7cebf8641402ccd5257e37b58c09888b7cebf8641402ccd5257e37b58c05ab1097ab9864140",-97.93568284,35.05261258)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2,W2,-D2,D2,EAVE,EAVE+0.5,mat='trim')
    #STAGE2
    for i in range(9):
        t=(i+0.5)/9
        if i!=4: s.win(F,t,1.7,1.0,3.4)
        s.win(F,t,1.7,5.0,8.2); s.win(F,t,1.7,9.6,12.4)
        s.win(Bk,t,1.6,5.0,8.2); s.win(Bk,t,1.6,9.6,12.4)
    for t in (.18,.38,.58,.78):
        s.win(Lf,t,1.6,5.0,8.2); s.win(Lf,t,1.6,9.6,12.4); s.win(Rt,t,1.6,5.0,8.2); s.win(Rt,t,1.6,9.6,12.4)
    s.win(F,0.5,2.6,0.4,3.8,'door')
    #STAGE3
    for i in range(10):
        u=-W2+i*(W/9); s.box(u-0.35,u+0.35,-D2-0.22,-D2,3.8,13.0,mat='trim')
    s.band(-W2,W2,-D2,D2,12.9,13.5,mat='trim',off=0.18)
    s.box(-3.2,3.2,-D2-0.3,-D2,3.9,4.8,mat='accent')
    s.steps(F,0.5,w=5,top=0.5,n=3); s.chimney(-W2+4,D2-1.2,13.5,16.0,1.6)

    #STAGE5 fix: relief panels, fluted pilasters, dentil cornice read stronger
    for i in range(9):
        u=-W2+(i+0.5)*(W/9)
        s.box(u-0.85,u+0.85,-D2-0.34,-D2,8.35,9.45,mat='trim')  # relief panel above 2nd-floor window
        s.box(u-0.85,u+0.85,-D2-0.34,-D2,12.5,13.0,mat='trim')
    for i in range(10):
        u=-W2+i*(W/9)
        for du in (-0.22,0,0.22): s.box(u+du-0.06,u+du+0.06,-D2-0.38,-D2-0.2,3.8,12.9,mat='wall')  # fluting
        s.box(u-0.5,u+0.5,-D2-0.4,-D2,12.9,13.25,mat='trim')  # capital
    for i in range(36):
        u=-W2+0.6+i*(W-1.2)/35; s.box(u-0.18,u+0.18,-D2-0.42,-D2,13.25,13.55,mat='trim')  # dentils
    s.band(-W2,W2,-D2,D2,0,0.9,mat='accent',off=0.14)  # basement plinth

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 14.2m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
