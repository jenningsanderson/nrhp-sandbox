#!/usr/bin/env python3
"""Robert, Sallie Chisum, House (84002939), 801 W. Texas St., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking south/southwest). Sallie Chisum Robert House 1.5-story artificial stone Dutch Colonial Revival, gambrel roof large gabled dormers east+west, asphalt shingles wood siding/shingle gables dark red-brown, bay window three double-hung east, one-story segmental-arch arcaded porch piers across front, central door flanked wide windows segmental arches, rear service room/porches, rock-face warm brownish-grey smaller porch blocks smooth imposts/belt course, concrete porch floor/steps.
MATCH: Score 34.0 (>=34), 124m2 ML footprint 6.0m SE of point south side W. Texas St odd address front north (photo looking south, road evidence). Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 10.4x12.4m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002939"; NAME='Robert, Sallie Chisum, House'; GERS="2e2236ce-d32c-4afd-8f96-69088a97bdc7"
ANG=0; EAVE=4.2; TOTAL=8.1; W=10.4; D=12.4
OU=0.0; OV=0.0
WALL=[0.62, 0.54, 0.46, 1]; ROOF=[0.52, 0.37, 0.3, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.40631026666667,32.84303495)
FOOTPRINTS=[
 {'gersId': '2e2236ce-d32c-4afd-8f96-69088a97bdc7', 'version': 4, 'outline': [[-104.4063399, 32.8430301], [-104.4063408, 32.8429805], [-104.4062416, 32.8429792], [-104.4062394, 32.8430941], [-104.4063493, 32.8430956], [-104.4063506, 32.8430302]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d6631179011a5ac095850a69e86b4040f3c1d77c011a5ac03755f7c8e66b40409591c4dcff195ac0a89a0fbee66b404030568ad3ff195ac0ac79e981ea6b404029907ea0011a5ac064b37e8eea6b4040706df2a5011a5ac02a45e169e86b4040d6631179011a5ac095850a69e86b4040",-104.40631026666667,32.84303495)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1-1.9,0,EAVE)
    s.roof_gable(U0-0.55,U1+0.55,V0,V1-1.9,EAVE-0.85,EAVE+1.55,axis='v',over=0.25,gable='roof')  # gambrel lower slope, shingled gable
    s.roof_gable(OU-2.75,OU+2.75,V0+0.25,V1-2.15,EAVE+1.45,TOTAL,axis='v',over=0.25,gable='roof')  # gambrel upper slope, red-brown shingle gables
    CF=((U0,V1-1.9),(U1,V1-1.9))
    s.win(CF,0.5,1.25,0.2,2.9,'arch')
    for t in (0.18,0.82): s.win(CF,t,1.35,0.95,2.9,'arch')
    s.win(CF,0.5,0.95,5.0,6.4)
    for zz,ww in ((4.55,3.4),(5.35,2.7),(6.15,1.9)):  # shingle courses across the front gambrel gable
        s.box(OU-ww,OU+ww,V1-2.02,V1-1.88,zz,zz+0.14,mat='trim')
    for t in (0.3,0.62):
        s.win(Lf,t,1.0,0.95,2.9,'arch'); s.win(Bk,t,1.0,0.95,2.9,'arch')
    s.box(U1,U1+0.85,OV-1.55,OV+1.55,0,3.5,mat='wall')  # east bay, grounded
    for t in (0.24,0.5,0.76): s.win(((U1+0.85,OV-1.55),(U1+0.85,OV+1.55)),t,0.72,1.1,2.9)  # three double-hung bay windows
    s.dormer(U0+0.9,OV,'W',4.7,w=2.6,h=1.8,depth=1.7)
    s.dormer(U1-0.9,OV,'E',4.7,w=2.6,h=1.8,depth=1.7)
    s.box(U0,U1,V1-1.9,V1,0,0.35,mat='trim')
    for cu in (U0+0.55,OU-2.4,OU+2.4,U1-0.55):
        s.box(cu-0.3,cu+0.3,V1-0.65,V1-0.05,0.35,2.88,mat='wall')
    s.box(U0,U1,V1-0.7,V1,2.88,3.35,mat='wall')  # arcaded porch entablature, lowered to photo
    for t in (0.25,0.5,0.75): s.win(((U0,V1-0.38),(U1,V1-0.38)),t,1.55,0.55,2.86,'arch')  # segmental arches, photo height
    for cu in (U0+0.55,OU-2.4,OU+2.4,U1-0.55):
        s.box(cu-0.42,cu+0.42,V1-0.72,V1-0.02,2.5,2.72,mat='trim')  # smooth imposts
    s.band(U0,U1,V0,V1-1.9,0.85,1.05,mat='trim',off=0.07)
    s.chimney(OU-2.6,OV-2.5,6.9,8.4,0.62,mat='wall')
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories gambrel/dormers from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
