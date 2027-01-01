#!/usr/bin/env python3
"""Marlow Armory (94000282), 702 W. Main St., Marlow.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1935-37 WPA Marlow Armory, one-story 140x125 ft red brick cast-concrete detail, south barrel-roof drill section, flat-roof north admin/garage, stepped entrance bay north, castellated parapet, corner/central pilasters pediment caps, herringbone brick panels over windows, narrow vertical steel multi-light windows, arched entry surround, overhead vehicle doors. Photo viewed: barrel end, stepped entry, garage doors.
MATCH: Score 115 name-sim 1.00 point-in-footprint area 1440 m2; identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.3deg, u -17.6..20.3 m, v -23.3..18.7 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000282"; NAME="Marlow Armory"; GERS="e0fa3bc7-bd0c-407b-bd6f-68fa574419e3"
ANG=-0.33; EAVE=5.4; TOTAL=8.8; W=37.9; D=42.0
U0=-17.61; U1=20.27; V0=-23.33; V1=18.67
WALL=[0.52, 0.27, 0.22, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.96394632,34.64728384)
FOOTPRINTS=[
 {'gersId': 'e0fa3bc7-bd0c-407b-bd6f-68fa574419e3', 'version': 5, 'outline': [[-97.9641157, 34.6474536], [-97.9641168, 34.6473045], [-97.9641384, 34.6473046], [-97.9641401, 34.6470737], [-97.9637265, 34.6470717], [-97.9637248, 34.6473051], [-97.9638047, 34.6473055], [-97.9638036, 34.647452], [-97.9641157, 34.6474536]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d9435612b47d58c0b7d672c2df5241408c61f316b47d58c0dd06b5dfda52414056348c71b47d58c072c68be0da524140c790ad78b47d58c005cd9d4fd352414078f2e9b1ad7d58c064d5d63ed35241400696c8aaad7d58c05a84bde4da524140ca8ee8f9ae7d58c0ae8218e8da52414018714bf5ae7d58c06add06b5df524140d9435612b47d58c0b7d672c2df524140",-97.96394632,34.64728384)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V0+25,0,5.4)
    s.roof_gable(U0,U1,V0,V0+25,5.4,8.8,axis='v',over=0.15)
    s.walls(U0,U1,V0+25,V1,0,5.8)
    s.box(U0,U1,V0+25,V1,5.8,6.15,mat='roof')
    for t in [i/10 for i in range(1,10)]:
        s.win(Lf,t,0.8,1.7,4.6); s.win(Rt,t,0.8,1.7,4.6)
    for t in (0.14,0.3,0.7,0.86): s.win(F,t,0.95,1.6,4.5)
    s.win(F,0.5,1.7,0.15,3.5,'arch')
    s.win(F,0.06,2.9,0.1,3.3,'door'); s.win(F,0.94,2.9,0.1,3.3,'door')
    for t in (0.2,0.4,0.6,0.8): s.win(Bk,t,0.8,1.7,4.6)
    s.box(-2.1,2.1,V1-0.4,V1+0.55,0,7.1,mat='wall')
    s.box(-1.5,1.5,V1-0.4,V1+0.65,7.1,7.75,mat='trim')
    for u in [U0+2.2+i*4.3 for i in range(8)]:
        s.box(u,u+2.0,V1-0.25,V1+0.18,6.15,6.75,mat='wall')
    for u,v in [(U0,V0),(U0,V1),(U1,V0),(U1,V1),(0,V0)]:
        s.box(u-0.6,u+0.6,v-0.6,v+0.6,0,6.35,mat='wall')
    s.band(U0,U1,V0+25,V1,5.4,5.8,mat='trim',off=0.1)
    s.steps(F,0.5,w=3.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.8m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
