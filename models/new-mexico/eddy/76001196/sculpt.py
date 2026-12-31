#!/usr/bin/env python3
"""First National Bank of Eddy (76001196), 303 W. Fox St., Carlsbad.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (NE corner looking SW). First National Bank of Eddy 1890, 55x85ft two-story brick Fox/Canal corner, parapet concealing sloping metal roof, yellow-dark pink brick, cast-iron trim simulated stone, NE bank iron front plate glass Fox+Canal corner entry cast-iron columns low pediment sheet-metal string course, second windows semicircular arch single/pairs/triples continuous lintel sill course, NE corner stone 'First National Bank', sheet-metal cornice/parapet, large sheet-metal pyramid NE corner, NW triangular gable pediment.
MATCH: Assumptive nearest <=25m: 374m2 ML footprint 9.5m SE of point, 25.0x15.3m converging with documented 85x55ft (25.9x16.8m) at Fox/Canal SE corner; score 30.5, road evidence corner. Named Carlsbad National Bank 278m north rejected by distance/name. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 25.0x15.3m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76001196"; NAME='First National Bank of Eddy'; GERS="24c60abe-944d-408d-bc2a-7253f7e38580"
ANG=0; EAVE=8.2; TOTAL=9.4; W=25.0; D=15.3
OU=0.0; OV=0.0
WALL=[0.57, 0.33, 0.25, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-104.2292273,32.418982299999996)
FOOTPRINTS=[
 {'gersId': '24c60abe-944d-408d-bc2a-7253f7e38580', 'version': 4, 'outline': [[-104.2293611, 32.4190499], [-104.229359, 32.4189118], [-104.2290935, 32.4189147], [-104.2290956, 32.4190528]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000060de2ddaad0e5ac02ff2576da3354040c5025fd1ad0e5ac04974e0e69e3540407a8ec877a90e5ac0262834ff9e354040146a9780a90e5ac00ca6ab85a335404060de2ddaad0e5ac02ff2576da3354040",-104.2292273,32.418982299999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(U0,U1,V0,V1,EAVE,TOTAL-0.25)  # brick parapet concealing the sloping metal roof
    s.box(U0+0.9,U1-0.9,V0+0.9,V1-0.9,EAVE,TOTAL-0.55,mat='roof')  # roof plane inset/demoted behind parapet
    s.pyramid(U1-2.0,V1-2.0,3.15,3.15,TOTAL-0.45,TOTAL+3.5,mat='roof')  # large sheet-metal corner pyramid
    s.column(U1-2.0,V1-2.0,TOTAL+3.3,TOTAL+4.15,0.09)  # pyramid finial
    for t in (0.12,0.30,0.55,0.72): s.win(F,t,2.7,0.55,3.8)  # plate-glass iron front, dark glass
    s.win(F,0.90,1.7,0.15,3.7,'door')
    for t in (0.10,0.22,0.38,0.48,0.64,0.74,0.90): s.win(F,t,1.2,4.95,7.65,'arch')
    for t in (0.25,0.55,0.82):
        s.win(Rt,t,2.2,0.65,3.7); s.win(Rt,t,1.05,5.0,7.6,'arch')
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.05,5.0,7.6,'arch'); s.win(Bk,t,1.05,5.0,7.6,'arch')
    s.band(U0,U1,V0,V1,4.05,4.55,mat='trim',off=0.12)
    s.band(U0,U1,V0,V1,7.75,8.2,mat='trim',off=0.13)
    s.band(U0,U1,V0,V1,4.75,4.95,mat='trim',off=0.07)
    for i in range(6): s.column(U0+2.2+i*(W-4.4)/5,V1+0.25,0,4.05,0.11)  # cast-iron front columns
    for cv in (V1-1.2,V1-3.4,V1-5.6): s.column(U1+0.25,cv,0,4.05,0.11)  # corner iron front returns
    s.box(U1-3.6,U1+0.3,V1-0.1,V1+0.45,3.85,4.25,mat='trim')  # corner-entry entablature
    s.roof_gable(U1-3.4,U1+0.2,V1-0.15,V1+0.5,4.25,4.95,axis='v',over=0.12,gable='trim')  # low corner pediment
    s.box(U0+0.4,U0+4.6,V1,V1+0.35,8.2,9.15,mat='wall')  # NW triangular pediment base
    s.roof_gable(U0+0.4,U0+4.6,V1-0.3,V1+0.4,9.15,9.95,axis='v',over=0.1,gable='wall')
    s.box(U1-5.2,U1-0.2,V1,V1+0.22,6.85,7.8,mat='trim')  # 'First National Bank' corner stone, street face
    s.box(U1,U1+0.22,V1-5.2,V1-0.2,6.85,7.8,mat='trim')  # corner stone returns on Canal face
    for i in range(7): s.box(U1-4.9+i*0.66,U1-4.55+i*0.66,V1+0.22,V1+0.3,7.12,7.52,mat='accent')  # incised lettering bars
    for i in range(7): s.box(U1+0.22,U1+0.3,V1-4.9+i*0.66,V1-4.55+i*0.66,7.12,7.52,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two tall stories + parapet/pyramid from Section 7/photo; Overture height 6.9m low.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
