#!/usr/bin/env python3
"""William Hale House (80000309), 5 Hale St., Dover.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
Rectangular 3-story frame, narrow clapboards, stringcourses between stories, 3 bays by 5, 36x48 ft, low-pitched hipped roof, north front central portico (2 fluted Roman Doric columns + pilasters, arched door, fanlight, sidelights), 6/6 sash 1st/2nd, 3/3 half-size 3rd, louvered shutters, east side door with dentil/triglyph entablature, modillion+d dentil cornice, 3 flared chimney stacks (both ends + rear center). Photo viewed: white clapboard, dark shutters, portico, end chimneys.
MATCH: Top candidate score 47.1, name 'William Hale House', dist 36.0 m, area 200.1 m2 (footprint larger than 36x48 ft main block, includes portico/ell); score>=34 with margin, confident.
Anchor = footprint ring vertex-mean (-70.8747467,43.1932581), never NRHP point.
Frame: u at 19.8 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000309"; NAME="William Hale House"; GERS="29b5b455-a72d-49ba-9b14-4ed0b721497d"
ANG=19.8; EAVE=9.0; TOTAL=10.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.16, 0.18, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-70.8747467,43.1932581)
FOOTPRINTS=[{'gersId': '29b5b455-a72d-49ba-9b14-4ed0b721497d', 'version': 1, 'outline': [[-70.874778, 43.193204], [-70.8746156, 43.1932467], [-70.8746658, 43.1933481], [-70.8748621, 43.1932965], [-70.8748119, 43.1931951], [-70.874778, 43.193204]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000a950dd5cfcb751c06bba9ee8ba98454092a4b5b3f9b751c0ac47d04ebc984540807b4386fab751c0331f6ba1bf984540a2009bbdfdb751c034f790f0bd984540b4290debfcb751c0ac1ff69dba984540a950dd5cfcb751c06bba9ee8ba984540",-70.8747467,43.1932581)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.3,7.3,-5.5,5.5,0,EAVE)
    s.roof_hip(-7.3,7.3,-5.5,5.5,EAVE,TOTAL,3.2,over=0.45)
    F=((-7.3,5.5),(7.3,5.5)); Bk=((7.3,-5.5),(-7.3,-5.5)); Lf=((-7.3,-5.5),(-7.3,5.5)); Rt=((7.3,5.5),(7.3,-5.5))
    for u in (-5.8,-2.9,2.9,5.8):
        s.win(F,(u+7.3)/14.6,0.95,1.2,3.3); s.win(F,(u+7.3)/14.6,0.95,4.3,6.4)
    for u in (-5.8,-2.9,0,2.9,5.8): s.win(F,(u+7.3)/14.6,0.9,7.3,8.6)
    s.win(F,0.5,1.25,0.55,3.35,'arch')
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,0.9,1.2,3.3); s.win(seg,t,0.9,4.3,6.4); s.win(seg,t,0.85,7.3,8.6)
    for t in (0.18,0.38,0.62,0.82):
        s.win(Bk,t,0.9,1.2,3.3); s.win(Bk,t,0.9,4.3,6.4)
    s.box(-1.9,1.9,5.5,7.1,3.75,4.05,mat='trim')
    s.column(-1.55,6.8,0.55,3.75,0.14); s.column(1.55,6.8,0.55,3.75,0.14)
    s.steps(F,0.5,w=2.2,top=0.55,n=3)
    for h in (3.65,6.75): s.band(-7.3,7.3,-5.5,5.5,h,h+0.22,mat='trim',off=0.07)
    s.band(-7.3,7.3,-5.5,5.5,8.65,9.0,mat='trim',off=0.12)
    s.brackets(((-7.3,5.85),(7.3,5.85)),8.95,n=14)
    s.chimney(-6.4,0,EAVE-0.5,TOTAL+1.5,w=0.95); s.chimney(6.4,0,EAVE-0.5,TOTAL+1.5,w=0.95); s.chimney(0,-4.6,EAVE-0.5,TOTAL+1.2,w=0.9)
    s.band(-7.3,7.3,-5.5,5.5,0,0.55,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 10.6m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
