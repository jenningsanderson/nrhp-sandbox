#!/usr/bin/env python3
"""First Methodist Church Building (80003250), 105 W. 1st St., Atoka.
Evidence: Section 7 read; Photos PDF viewed (frontal west, oblique with dome). 1915 modified Palladian/Greek Classic Revival buff-brick church 63x78ft two-storey with balcony, dome, Doric columns, Palladian stained-glass windows, circular entry facing southeast, gabled roof, 1954 educational wing 27ft wide attached west entered from south. Modelled main block + west wing, circular SE entry drum with columns, central dome on drum.
MATCH: nearest cand0 score 31.3 dist 8.7m area 179m2 fragment; candidates are ML fragments around point (408m2 S, 214m2 NE), none is whole 457m2 church. Modelled documented block centred on NRHP point in cand0 frame, identity_held fragmented footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16deg, u -6.0..13.2m, v -11.9..11.9m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003250"; NAME='First Methodist Church Building'; GERS="1277e7fc-82be-462d-8211-a8d52e991ac8"
ANG=-16; EAVE=7.6; TOTAL=10.6
U0=-6.0; U1=13.2; V0=-11.9; V1=11.9
WALL=[0.76, 0.64, 0.46, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.12811368,34.38516441)
FOOTPRINTS=[{'gersId': '1277e7fc-82be-462d-8211-a8d52e991ac8', 'version': 4, 'outline': [[-96.1281945, 34.3852077], [-96.1281256, 34.3851906], [-96.1281618, 34.3850911], [-96.1280782, 34.3850704], [-96.1280612, 34.3851171], [-96.1280808, 34.385122], [-96.1280372, 34.3852417], [-96.1281701, 34.3852747], [-96.1281945, 34.3852077]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bc41b456340858c06dd5647c4e314140f271b735330858c002ddf2ec4d3141402de68ccd330858c0863d48aa4a3141402815e86e320858c02d54a3fc49314140bd789a27320858c0b0d062844b314140b7cfcf79320858c02d7c7dad4b314140f8aaf0c2310858c019479b994f314140cef45cf0330858c0f43c6eae50314140bc41b456340858c06dd5647c4e314140",-96.12811368,34.38516441)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-14.2,-6.0,-11.9,11.9,0,6.4)  # 1954 educational wing west
    s.roof_gable(-14.2,-6.0,-11.9,11.9,6.4,8.4,axis='v',over=0.3)
    s.cyl(13.2,-11.9,3.4,0,7.6,mat='wall')  # circular SE entry drum
    s.cyl(3.6,0,5.4,8.4,10.4,mat='wall'); s.cone(3.6,0,5.9,10.4,13.4)  # dome drum + dome (cone approx, enlarged stage5)
    # Stage 2: openings/features
    # Stage 5 fix: Palladian stained-glass windows, larger dome, entry door
    for seg in (F,Bk):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.85,2.1,6.6,'arch')  # Palladian centre light
            s.win(seg,t-0.055,0.62,2.1,5.2); s.win(seg,t+0.055,0.62,2.1,5.2)  # side lights
    for t in (0.25,0.55,0.85):
        s.win(Rt,t,1.5,2.1,6.2,'arch')
        s.win(((-14.2,-11.9),(-14.2,11.9)),t,1.25,1.4,4.6)  # educational wing W
        s.win(((-14.2,11.9),(-6.0,11.9)),t,1.25,1.4,4.6)
    s.win(((16.6,-11.9),(13.2,-15.3)),0.5,1.6,0.15,3.8,'door')  # circular SE entry
    s.band(U0,U1,V0,V1,6.85,7.25,mat='trim',off=0.1)  # entablature
    # Stage 3: materials/refinement
    for a in range(0,360,45):
        import math as _m; s.column(13.2+3.7*_m.cos(_m.radians(a)),-11.9+3.7*_m.sin(_m.radians(a)),0,7.6,0.24)  # Doric columns entry drum
    s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.10)
    s.steps(Bk,0.88,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
