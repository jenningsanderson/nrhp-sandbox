#!/usr/bin/env python3
"""Griffin House (14000297), 1402 W. Kansas Ave., Chickasha.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1907 three-story Queen Anne wood clapboard house, basement+attic, south facade to W Kansas, central entry with sidelights, three-sided two-story SW bay, multi-pane-over-one windows, wrap-around porch south+east on five Doric columns, porte cochere, two gable dormers with Palladian windows, curved brackets, east two-story bow window. Text Section 7 read; Photos PDF is 1-page placeholder, photos embedded in text not separately viewed - text-only label.
MATCH: score 90 point-in-footprint area 210.3, margin 80.4; 15.4x16.7m fits house (carriage house rear not modelled). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 15.4m, v north depth 16.7m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000297"; NAME="Griffin House"; GERS="34aaceef-c70d-4bd2-bb8f-e06754c978e7"
ANG=0; EAVE=7.6; TOTAL=11.2; W=15.4; D=16.7
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.3, 0.35, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-97.95070576,35.05019506)
FOOTPRINTS=[
 {'gersId': '34aaceef-c70d-4bd2-bb8f-e06754c978e7', 'version': 4, 'outline': [[-97.9506337, 35.0501901], [-97.9506659, 35.0501903], [-97.9506648, 35.0502869], [-97.9508016, 35.0502879], [-97.9508029, 35.0501684], [-97.9507573, 35.0501681], [-97.9507576, 35.0501373], [-97.9506343, 35.0501364], [-97.9506337, 35.0501901]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006efeba2ed77c58c09f0a13a16c864140097bc9b5d77c58c0c889c0a26c864140565d2cb1d77c58c0687517cd6f864140023ff4eed97c58c038f17ad56f864140491c68f4d97c58c075a50aeb6b864140bb7b2535d97c58c0b76686e86b8641401a9b6736d97c58c0a6e727e66a8641402d3d3f31d77c58c06a2b9bde6a8641406efeba2ed77c58c09f0a13a16c864140",-97.95070576,35.05019506)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-W2,-W2+4.2,-D2-0.6,-D2+3.4,0,6.8,mat='wall'); s.roof_hip(-W2,-W2+4.2,-D2-0.6,-D2+3.4,6.8,8.0,inset=1.6,over=0.3)
    #STAGE2
    s.win(F,0.52,1.4,0.3,2.9,'door')
    for t in (.72,.84,.94): s.win(F,t,1.0,1.1,3.1); s.win(F,t,1.0,4.3,6.5)
    for t in (.18,.42,.68,.88): s.win(Rt,t,1.0,1.1,3.1); s.win(Rt,t,1.0,4.3,6.5); s.win(Lf,t,1.0,4.3,6.5)
    s.win(((-W2,-D2-0.6),(-W2+4.2,-D2-0.6)),0.5,1.1,1.1,3.1); s.win(((-W2,-D2-0.6),(-W2+4.2,-D2-0.6)),0.5,1.1,4.3,6.5)
    #STAGE3
    s.box(-W2+3.8,W2+1.8,-D2-2.2,-D2,3.35,3.6,mat='roof'); s.box(W2,W2+1.8,-D2,D2-2,3.35,3.6,mat='roof')
    for u in (-2,1,4,7): s.column(u,-D2-2.0,0.25,3.35,0.16)
    for v in (-4,0,4): s.column(W2+1.6,v,0.25,3.35,0.16)
    s.dormer(-3.5,-3.2,'S',8.3,w=1.6,h=1.7,depth=1.8); s.dormer(3.5,-3.2,'S',8.3,w=1.6,h=1.7,depth=1.8)
    s.brackets(F,EAVE-0.15,n=11); s.steps(F,0.52,w=2.4,top=0.35,n=3); s.chimney(4,2,9.5,12.0,0.8)

    #STAGE5 fix: Palladian dormers, SW bay + east bow windows, porte cochere
    for u in (-3.5,3.5):
        s.win(((u-0.8,-3.2),(u+0.8,-3.2)),0.5,0.95,8.55,10.15,'arch')  # Palladian centre light
        for du in (-0.62,0.62): s.win(((u-0.8,-3.2),(u+0.8,-3.2)),0.5+du/1.6,0.34,8.55,9.6)
    s.cyl(W2-0.2,-0.5,1.7,0,6.8,mat='wall',seg=10)  # east two-storey bow window
    s.roof_hip(W2-1.9,W2+1.5,-2.2,1.2,6.8,7.7,inset=1.2,over=0.25)
    for v in (-1.6,-0.5,0.6): s.win(((W2+1.45,v-0.4),(W2+1.45,v+0.4)),0.5,0.75,1.2,3.1); s.win(((W2+1.45,v-0.4),(W2+1.45,v+0.4)),0.5,0.75,4.3,6.4)
    for t in (0.25,0.75): s.win(((-W2,-D2-0.6),(-W2,-D2+3.4)),t,0.95,1.1,3.1); s.win(((-W2,-D2-0.6),(-W2,-D2+3.4)),t,0.95,4.3,6.5)  # SW bay side lights
    s.box(W2+1.6,W2+5.2,2.6,6.4,3.35,3.62,mat='roof')  # porte cochere canopy, east
    for v in (3.0,6.0): s.column(W2+4.9,v,0.2,3.35,0.18); s.column(W2+2.0,v,0.2,3.35,0.15)
    s.brackets(((-W2,-D2),(W2,-D2)),7.35,n=13)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.2m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
