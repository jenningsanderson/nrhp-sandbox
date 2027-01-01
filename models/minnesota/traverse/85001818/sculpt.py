#!/usr/bin/env python3
"""Chicago, Milwaukee, and St. Paul Depot (85001818), Broadway Ave. and Front St., Wheaton.
Evidence: NPS nomination Section 7 read + Photos PDF viewed (photos 1,3). Circa 1906
one-story woodframe combination depot, standardized Milwaukee Road plan: long building,
tall double-pitched hipped roof, wide overhanging eaves with exposed rafters, clapboard
siding light above dark wainscot (photos), rectangular 6/6 sash, west trackside facade
with bay window, two passenger doors with transoms, two large freight doors (+ later
garage door west freight room); waiting rooms south, office centre, freight room north;
two brick chimneys on ridge (photos); museum sign on south/west (lettering not modelled).
MATCH: GERS 10d944f8-62c4-4457-bb6d-27e5456c2601 v1 score 38.8 dist 1.2m area 420.2m2,
margin 14.9 over 760m2 neighbour north (rejected: oversize, farther); 37.3x11.2m rotated
rectangle fits long depot plan, long axis NW-SE parallel to former track bed west side.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.16m at 30.8deg (NE), v length 37.34m (NW, +v=north/freight end),
trackside facade at -u. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="85001818"; NAME="Chicago, Milwaukee, and St. Paul Depot"; GERS="10d944f8-62c4-4457-bb6d-27e5456c2601"
ANG=30.8; EAVE=3.6; TOTAL=7.4; W=11.16; D=37.34
WALL=[0.82,0.78,0.68,1]; ROOF=[0.45,0.42,0.40,1]; ACCENT=[0.20,0.16,0.13,1]; TEXTURE="clapboard"
ANCHOR=(-96.500197275,45.804683125)
FOOTPRINTS=[{'gersId': '10d944f8-62c4-4457-bb6d-27e5456c2601', 'version': 1, 'outline': [[-96.500011, 45.8045644], [-96.50026, 45.8048535], [-96.5003835, 45.8048019], [-96.5001346, 45.8045127], [-96.500011, 45.8045644]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa28232e002058c04fc35cf7fbe64640cedf8442042058c01b49827005e7464050fd8348062058c01c21a8bf03e7464046a68d34022058c0bbdbab45fae64640fa28232e002058c04fc35cf7fbe64640",-96.500197275,45.804683125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
West=((-W2,-D2),(-W2,D2)); East=((W2,D2),(W2,-D2))
South=((-W2,-D2),(W2,-D2)); North=((W2,D2),(-W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (passenger/office south tall hip, freight north lower hip)
    s.walls(-W2,W2,-D2,7.0,0,EAVE)
    s.walls(-W2,W2,7.0,D2,0,3.3)
    s.roof_hip(-W2,W2,-D2,7.0,EAVE,TOTAL,inset=4.2,over=0.95)
    s.roof_hip(-W2,W2,7.0,D2,3.3,6.0,inset=3.8,over=0.9)
    # Stage 2: openings -- west trackside: waiting windows, 2 passenger doors, bay, freight doors
    for t in (0.05,0.12,0.30,0.37,0.60):
        s.win(West,t,1.0,1.25,3.05)
    s.win(West,0.21,1.15,0.15,2.95,'door'); s.win(West,0.52,1.15,0.15,2.95,'door')
    for t in (0.73,0.85):
        s.win(West,t,2.6,0.15,3.0,'door')  # large freight doors
    s.win(West,0.95,2.4,0.15,2.9,'door')   # later garage door, west freight room
    # east (street) side: regular 6/6 rhythm, plainer freight end
    for t in (0.08,0.16,0.26,0.36,0.46,0.56,0.64):
        s.win(East,t,1.0,1.25,3.05)
    s.win(East,0.80,1.0,1.35,2.9); s.win(East,0.90,1.15,0.15,2.8,'door')
    # south end (photo 1): two tall windows; north end freight door + window
    s.win(South,0.28,1.0,1.25,3.05); s.win(South,0.72,1.0,1.25,3.05)
    s.win(North,0.35,2.2,0.15,2.9,'door'); s.win(North,0.72,1.0,1.35,2.9)
    # Stage 3: materials/refinement -- dark wainscot line, bay window, chimneys, signs, brackets
    s.band(-W2,W2,-D2,D2,0.0,0.32,mat='accent',off=0.05)
    s.band(-W2,W2,-D2,D2,1.12,1.24,mat='accent',off=0.05)
    s.band(-W2,W2,-D2,7.0,3.38,3.6,mat='accent',off=0.06)
    # projecting bay window, west office (v approx -0.7), with own hip cap
    s.box(-W2-0.85,-W2+0.05,-2.5,1.1,0.55,3.15,mat='wall')
    s.pyramid(-W2-0.4,-0.7,0.75,2.05,3.15,3.75)
    Bay=((-W2-0.85,-2.5),(-W2-0.85,1.1))
    for t in (0.22,0.5,0.78):
        s.win(Bay,t,0.95,1.25,2.95)
    s.chimney(0,-8.0,6.0,8.25,0.85,mat='accent')
    s.chimney(0,2.5,6.0,8.25,0.85,mat='accent')
    s.box(-3.6,3.6,-D2-0.10,-D2+0.02,2.55,3.25,mat='trim')  # museum sign band, south (lettering not modelled)
    s.brackets(West,3.45,n=26); s.brackets(East,3.45,n=26)
    s.steps(West,0.21,w=1.8,top=0.3,n=2); s.steps(West,0.52,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.4m (chimneys 8.25m) from one-story form + photo roof proportion; no Overture height (null).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
