#!/usr/bin/env python3
"""Aztec Ruins Administration Building--Museum (96001041), Approximately .75 mi. N of US 550, on outskirts of Aztec, Aztec Ruins National Monument, Aztec.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (south elevation 1958 museum addition). Aztec Ruins Administration Building-Museum: stone nucleus residence/display room 1919-25 stuccoed 1934, flat roof parapet, south portale on inverted juniper posts low stone wall, T-shaped entries ribbon lights, paired 6-light casements, 1934-35 lobby, 1958 concrete-block museum SE + restroom/library wings, later collections/access additions. Complex modelled as matched building only.
MATCH: Score 43.5 (>=34), 605m2 footprint named Aztec Ruins Visitor Center 9.7m from point — same building in current use; name convergence. West Great House candidate rejected by name. Anchor unverified, complex additions merged in trace.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 36.0x15.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96001041"; NAME='Aztec Ruins Administration Building--Museum'; GERS="1a4ebc82-7aa0-471a-b513-742cfabe96e4"
ANG=180; EAVE=4.2; TOTAL=5.6; W=36.0; D=15.0
OU=0.0; OV=0.0
WALL=[0.76, 0.68, 0.56, 1]; ROOF=[0.55, 0.48, 0.4, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stucco"
ANCHOR=(-108.00028964210526,36.83457132631579)
FOOTPRINTS=[
 {'gersId': '1a4ebc82-7aa0-471a-b513-742cfabe96e4', 'version': 1, 'outline': [[-108.0004555, 36.8345542], [-108.0004559, 36.8344937], [-108.0003728, 36.8344933], [-108.0003727, 36.8345185], [-108.000298, 36.8345181], [-108.000282, 36.834518], [-108.0002622, 36.8345179], [-108.0001454, 36.8345173], [-108.0001455, 36.8345084], [-108.0000288, 36.8345078], [-108.0000278, 36.8346368], [-108.0000277, 36.8346465], [-108.000236, 36.8346475], [-108.0003186, 36.8346479], [-108.0003184, 36.8346699], [-108.0004785, 36.8346707], [-108.0004789, 36.8346176], [-108.000399, 36.8346172], [-108.0003995, 36.8345539]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000009d66817607005bc0a6de09acd26a4240c7e52e7807005bc0e91b87b0d06a4240b5f3a21b06005bc0951d2cadd06a4240eb93371b06005bc018b49080d16a42404510e7e104005bc0c4b5357dd16a4240c231cb9e04005bc030f65e7cd16a4240331bbf4b04005bc09b36887bd16a4240ab0fda6102005bc01eb97f76d16a4240766f456202005bc05f1ed72bd16a4240b8c3cb7800005bc0e2a0ce26d16a4240d0059a7400005bc0e004f060d56a424006a62e7400005bc0459c4eb2d56a42400a12dbdd03005bc01618b2bad56a424027254e3805005bc069160dbed56a42409265773705005bc051ba9976d66a42407976f9d607005bc0f7b64f7dd66a4240a3f5a6d807005bc04055e0bfd46a4240dffc868906005bc0ec5685bcd46a4240d3db9f8b06005bc0e89f85a9d26a42409d66817607005bc0a6de09acd26a4240",-108.00028964210526,36.83457132631579)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Phased complex articulated in three set-back blocks, not one slab:
    # 1919-25 nucleus (west, taller), 1934 lobby (centre, recessed), 1958 museum (east) + wing.
    s.walls(U0,OU-5,V0,V1,0,5.0); s.box(U0-0.18,OU-4.82,V0-0.18,V1+0.18,5.0,5.42,mat='wall')  # nucleus parapet cap
    s.box(U0+0.7,OU-5.7,V0+0.7,V1-0.7,5.42,5.6,mat='roof')  # nucleus roof inset behind parapet
    s.band(U0,OU-5,V0,V1,0,0.85,mat='accent',off=0.1)  # green stone base, nucleus reads first
    s.walls(OU-5,OU+3,V0,V1-1.4,0,EAVE); s.box(OU-5.15,OU+3.15,V0-0.15,V1-1.25,4.2,4.58,mat='wall')
    s.box(OU-4.3,OU+2.3,V0+0.7,V1-2.1,4.58,4.74,mat='roof')
    s.walls(OU+3,U1-6,V0,V1,0,3.7,mat='trim')  # 1958 museum demoted: lower, paler block
    s.box(OU+2.85,U1-5.85,V0-0.15,V1+0.15,3.7,4.05,mat='wall')
    s.box(OU+3.7,U1-6.7,V0+0.7,V1-0.7,4.05,4.2,mat='roof')
    s.walls(U1-6,U1,V0+1.5,V1,0,3.3,mat='trim')  # later wing demoted further
    s.box(U1-6.15,U1+0.15,V0+1.35,V1+0.15,3.3,3.62,mat='wall')
    for i,hh in enumerate((5.85,5.55,5.95)):  # stepped parapet blocks, nucleus
        s.box(U0+1.2+i*4.4,U0+4.2+i*4.4,V1-0.3,V1+0.18,5.0,hh,mat='wall')
    NF=((U0,V1),(OU-5,V1)); LF=((OU-5,V1-1.4),(OU+3,V1-1.4)); MF=((OU+3,V1),(U1,V1))
    s.win(NF,0.5,1.35,0.2,2.9,'door')
    for t in (0.18,0.82): s.win(NF,t,1.5,1.05,2.95)  # paired 6-light casements, larger
    s.win(LF,0.5,1.7,0.2,3.0,'door')  # T-shaped lobby entry
    for t in (0.16,0.84): s.win(LF,t,1.5,1.05,2.95)
    for t in (0.14,0.34,0.56,0.76,0.92): s.win(MF,t,1.45,1.05,2.9)
    for t in (0.15,0.3,0.45,0.6,0.75,0.9): s.win(((U1,V0),(U0,V0)),t,1.25,1.15,2.85)
    s.win(Lf,0.45,1.3,1.15,2.85); s.win(Rt,0.45,1.3,1.15,2.85)
    for t in (0.12,0.25,0.38,0.62,0.75,0.88): s.win(NF,t,0.85,3.55,4.25)  # ribbon lights
    s.box(U0+0.8,OU-5.8,V1,V1+2.1,0,0.6,mat='wall')  # south portale low stone wall
    s.box(U0+0.8,OU-5.8,V1,V1+2.3,3.3,3.58,mat='roof')  # portale roof
    for i in range(6): s.column(U0+1.6+i*((OU-5.8)-(U0+1.6))/5,V1+1.95,0.6,3.3,0.21)  # inverted juniper posts, thickened
    for i in range(14): s.box(U0+1.2+i*(W-8)/13-0.11,U0+1.2+i*(W-8)/13+0.11,V1-0.1,V1+0.55,3.62,3.88,mat='accent')  # viga ends
    s.band(U0,OU-5,V0,V1,3.28,3.5,mat='accent',off=0.09)  # green stone band
    s.band(OU+3,U1-6,V0,V1,3.6,3.95,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story flat-roof Pueblo Revival from Section 7/photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
