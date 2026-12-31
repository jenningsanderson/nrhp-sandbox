#!/usr/bin/env python3
"""Alpine Elementary School (97000369), 11 and 12 Co. Rd. 2052, near jct. with US 180, Alpine.
Evidence: Alpine Elementary School: 1930 two-room one-story side-gabled red-limestone schoolhouse, uncoursed ashlar with white limestone quoins, galvanized corrugated metal roof, east main entry vestibule with stone piers/concrete arch/keystone and entry gablet, similar west rear arch, double doors, 2/2 and 4/4 double-hung windows, knee-braces/decorative shingles at gables; plus contributing 1938-39 white-limestone LDS ward chapel, 1.5-story cross-gabled, composition shingle, recessed porch, arched casements (modelled as secondary east block, simplified). Photo 1 (schoolhouse) viewed.
MATCH: score 90.0 point-in-footprint, dist 0.0 m, area 646.9 m2, margin 74.1; footprint merges schoolhouse + chapel + modules, two contributing masses modelled within it, internal division approximate. Identity high, complex footprint.
Frame: u width 19.0 m at 0 deg, v depth 11.0 m, centre offset (-3.5,5.0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000369"; NAME="Alpine Elementary School"; GERS="c81cf08b-134b-4079-9556-a991877459d3"
ANG=0; EAVE=3.7; TOTAL=6.9; W=19.0; D=11.0; OU=-4.5; OV=6.0  # stage-5: school aligned to NW footprint block
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.62, 0.63, 0.64, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="ashlar"  # stage-5 : red limestone (was tan)
ANCHOR=(-109.14173564,33.84746776)
FOOTPRINTS=[
 {'gersId': 'c81cf08b-134b-4079-9556-a991877459d3', 'version': 2, 'outline': [[-109.1416791, 33.8475781], [-109.1418961, 33.8475744], [-109.1418952, 33.8475386], [-109.1418942, 33.847497], [-109.1418067, 33.8474985], [-109.1418056, 33.8474545], [-109.1418842, 33.8474531], [-109.1418821, 33.8473695], [-109.1416255, 33.8473739], [-109.1416244, 33.8473334], [-109.141515, 33.8473353], [-109.1415193, 33.8475084], [-109.141662, 33.847506], [-109.1416611, 33.8474716], [-109.1417389, 33.8474703], [-109.1417395, 33.8474941], [-109.141677, 33.8474952], [-109.1416791, 33.8475781]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000b641374511495bc025276e707dec4040843b61d314495bc0a27664517dec404066dd9acf14495bc07f8c14257cec40407e1f69cb14495bc0a33a1dc87aec4040a3b6685c13495bc05c74b2d47aec4040f098cb5713495bc08c2c996379ec40406db477a114495bc069b2da5779ec4040d2d8a89814495bc05e10919a76ec4040e6b1666410495bc0f3fd79bf76ec40403394c95f10495bc07ce7bc6b75ec40402e39ee940e495bc0881fad7b75ec40402e50f7a60e495bc0eb8abe277bec404080457efd10495bc0f7949c137bec404062e7b7f910495bc0f7240bf379ec40408b04094012495bc0686a23e879ec40404a438d4212495bc0c786c9af7aec40401b66683c11495bc02cc203b97aec4040b641374511495bc025276e707dec4040",-109.14173564,33.84746776)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OU-W2,OU+W2,OV-D2,OV+D2,0,EAVE)
    s.roof_gable(OU-W2,OU+W2,OV-D2,OV+D2,EAVE,TOTAL,axis='u',over=0.45)
    # stage-5: chapel scaled down within SE footprint block (was oversize);
    # composition-shingle roof in dark wall mat, darker than school metal roof.
    s.walls(10.5,18.5,-12.5,-3.5,0,4.2,mat='trim')
    s.roof_gable(10.5,18.5,-12.5,-3.5,4.2,6.9,axis='v',over=0.4,mat='wall',gable='trim')
    s.walls(12.0,17.0,-6.5,-1.8,0,3.8,mat='trim')
    s.roof_gable(12.0,17.0,-6.5,-1.8,3.8,6.1,axis='u',over=0.35,mat='wall',gable='trim')
    # Stage 2: openings/features
    for t in (0.14,0.3,0.7,0.86):
        s.win(Bk,t,1.15,1.15,2.95); s.win(F,t,1.15,1.15,2.95)
    s.win(Bk,0.5,1.7,0.15,3.1,'arch')
    s.win(F,0.5,1.7,0.15,3.1,'arch')
    for t in (0.25,0.5,0.75): s.win(((18.5,-12.5),(18.5,-3.5)),t,1.0,1.4,3.4,'arch')
    s.win(((14.5,-1.8),(14.5,-6.5)),0.5,0.8,4.3,5.3,'disc')  # portal window
    # Stage 3: materials/refinement
    for du,dv in ((-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)):
        s.box(OU+du-0.32,OU+du+0.32,OV+dv-0.32,OV+dv+0.32,0,EAVE,mat='trim')
    s.box(OU-1.5,OU+1.5,OV-D2-0.55,OV-D2,3.25,3.45,mat='roof')
    s.pyramid(OU,OV-D2-0.28,1.7,0.55,3.45,4.35)
    s.chimney(OU-7.5,OV,5.2,6.8,0.6); s.chimney(OU+7.5,OV,5.2,6.8,0.6)
    s.steps(Bk,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7 m/total 6.1 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
