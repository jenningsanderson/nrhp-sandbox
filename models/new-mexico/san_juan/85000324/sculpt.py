#!/usr/bin/env python3
"""Austin-McDonald House (85000324), 501 Rio Grande, Aztec.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (3/4 view). Austin-McDonald (Koogler) House 501 Rio Grande: adobe first floor + frame second, both clapboard, hipped skirt between floors, paired two-story window bays wood-shingled, pointed shingles in gables/under porch eaves, porch at left with clapboard addition, rear additions, original 4-room adobe homestead enlarged c.1910. Photo: white 2-story, cross gables/dormer-like paired bays, lower shed additions.
MATCH: REASSIGNED by name/shape: top candidate aace88b2 is Saint Joseph Catholic Church (316m2, religious) rejected by name; 05529fc9 (294m2 square NW) rejected as institutional-scale square with no house subtype. Chosen a0e09db6 (203m2 cross-shaped residential/house trace, 19.5m, score 20.5) SE of point, cross plan converging with paired bays + rear additions. Assumptive, anchor unverified, front orientation inferred north to Rio Grande Ave.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 15.5x13.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000324"; NAME='Austin-McDonald House'; GERS="a0e09db6-9408-4fa0-8aaa-f1c3af6eda75"
ANG=0; EAVE=6.2; TOTAL=8.8; W=15.5; D=13.5
OU=0.0; OV=0.0
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-107.99120874166668,36.825609899999996)
FOOTPRINTS=[
 {'gersId': 'a0e09db6-9408-4fa0-8aaa-f1c3af6eda75', 'version': 1, 'outline': [[-107.9911244, 36.8256859], [-107.9912125, 36.8257105], [-107.9912401, 36.8256471], [-107.9912844, 36.8256594], [-107.991308, 36.8256052], [-107.9912633, 36.8255928], [-107.9912754, 36.8255651], [-107.9911878, 36.8255406], [-107.9911854, 36.8255461], [-107.9911511, 36.8255365], [-107.9911191, 36.82561], [-107.9911534, 36.8256196]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000211109956eff5ac059a25813b0694240bbb88d0670ff5ac05ebbb4e1b0694240f6fe507a70ff5ac0c444decdae6942403dc21f3471ff5ac047510c35af694240d8101c9771ff5ac02ab4626ead69424067ce9fdb70ff5ac013e85d06ad6942401415600e71ff5ac0079c001eac6942406e4cf49e6fff5ac096427b50ab6942407451e3946fff5ac0906b9e7eab6942403ef905056fff5ac0c093162eab694240393cce7e6eff5ac012a0a696ad6942406e94ab0e6fff5ac0e3772ee7ad694240211109956eff5ac059a25813b0694240",-107.99120874166668,36.825609899999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+1.5,U1-1.5,V0+2.5,V1,0,EAVE)
    s.roof_gable(U0+1.5,U1-1.5,V0+2.5,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(OU-3.2,OU+3.2,V0+2.5,V1,EAVE-0.5,TOTAL-0.4,axis='v',over=0.35)
    s.walls(U0+2.5,U1-2.5,V0,V0+2.5,0,2.8,mat='roof')  # rear addition demoted
    s.roof_shed_v(U0+2.5,U1-2.5,V0,V0+2.5,2.65,3.4)
    for cu in (OU-3.6,OU+3.6):  # paired two-story shingled window bays
        s.box(cu-1.3,cu+1.3,V1,V1+1.05,0,6.05,mat='roof')  # paired shingled bays, deepened
        s.roof_gable(cu-1.3,cu+1.3,V1,V1+1.05,6.05,7.05,axis='v',over=0.18,gable='roof')  # bay gable caps
        for t in (0.32,0.68):
            s.win(((cu-1.3,V1+1.05),(cu+1.3,V1+1.05)),t,0.95,1.05,2.9)
            s.win(((cu-1.3,V1+1.05),(cu+1.3,V1+1.05)),t,0.95,3.95,5.8)
    s.win(F,0.5,1.1,0.2,2.7,'door')
    Lf=((U0+1.5,V0+2.5),(U0+1.5,V1)); Rt=((U1-1.5,V1),(U1-1.5,V0+2.5))  # core wall planes
    for t in (0.3,0.7):
        s.win(Lf,t,0.9,1.1,2.8); s.win(Rt,t,0.9,1.1,2.8)
        s.win(Lf,t,0.9,4.0,5.7); s.win(Rt,t,0.9,4.0,5.7)
    s.box(U0+1.25,U1-1.25,V0+2.25,V1+0.3,3.18,3.48,mat='roof')  # hipped skirt ledge between floors
    s.box(U0+1.45,U1-1.45,V0+2.45,V1+0.12,3.48,3.68,mat='roof')  # skirt upper ledge
    s.brackets(F,6.05,n=15)  # pointed-shingle eave brackets
    s.band(U0+1.5,U1-1.5,V0+2.5,V1,2.95,3.18,mat='trim',off=0.1)
    s.box(U0+0.6,OU-1.4,V1,V1+1.9,0,0.3,mat='trim')
    s.box(U0+0.6,OU-1.4,V1,V1+2.05,2.95,3.2,mat='roof')
    for cu in (U0+1.0,OU-2.2,OU-1.6): s.column(cu,V1+1.75,0.3,2.95,0.11)
    s.rail(((U0+0.7,V1+1.8),(OU-1.5,V1+1.8)),0.35,1.25,n=9)  # decorative porch screen/rail
    s.win(F,0.5,0.75,6.7,7.5,'disc')  # pointed-shingle gable fan
    s.chimney(OU+2.2,OV+1.5,7.2,8.9,0.65,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories + cross gables from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
