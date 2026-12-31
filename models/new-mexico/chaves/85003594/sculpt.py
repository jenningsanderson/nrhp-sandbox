#!/usr/bin/env python3
"""Goddard, Robert H., House (85003594), Rt 3 E. on Mescalero Rd., Roswell.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking north). Robert H. Goddard House, one-story flat-roof adobe Pueblo Revival, stucco painted gray, irregular plan around inner courtyard, portal porch west side stone floor, garage converted living space circular window, parapet vigas (two either side, added section higher), four fireplaces. Photo: low gray stucco, flat parapet, vigas, circular window left, portal.
MATCH: Score 54.5, 369m2 footprint named Robert H. Goddard House 1.4m from point — name convergence. Courtyard plan merged in trace; model perimeter block, courtyard as roof inset massing note. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 27.0x19.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003594"; NAME='Goddard, Robert H., House'; GERS="c08c2b41-fbab-4074-90d9-d8432f3f1d46"
ANG=180; EAVE=3.9; TOTAL=4.5; W=27.0; D=19.0
OU=0.0; OV=0.0
WALL=[0.62, 0.62, 0.6, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stucco"
ANCHOR=(-104.5022920875,33.4315421875)
FOOTPRINTS=[
 {'gersId': 'c08c2b41-fbab-4074-90d9-d8432f3f1d46', 'version': 1, 'outline': [[-104.502369, 33.4315677], [-104.5023633, 33.4314171], [-104.5022307, 33.4314206], [-104.5022361, 33.4315657], [-104.5021152, 33.4315689], [-104.5021171, 33.4316204], [-104.5024535, 33.4316115], [-104.5024518, 33.4315656]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008d614ed026205ac046c1429c3db740407b0d66b826205ac0b3b7efac38b7404005e33b8c24205ac00de94bca38b74040b817e2a224205ac0a5c97b8b3db74040c5b4caa722205ac040bc53a63db74040cbd0c2af22205ac0aa2457563fb74040b090b93228205ac0ec89ae0b3fb740403f34982b28205ac0100aa58a3db740408d614ed026205ac046c1429c3db74040",-104.5022920875,33.4315421875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Irregular plan around a real inner courtyard void (was a solid block).
    CX0,CX1,CY0,CY1=OU-6.2,OU+4.2,OV-2.8,OV+4.1  # offset, irregular courtyard
    wings=[(U0,U1,CY1,V1,4.15),(U0,U1,V0,CY0,3.75),(U0,CX0,CY0,CY1,3.9),(CX1,U1,CY0,CY1,4.4)]
    for a,b,c,d,hh in wings:
        s.walls(a,b,c,d,0,hh)
        s.box(a-0.18,b+0.18,c-0.18,d+0.18,hh,hh+0.42,mat='wall')  # gray stucco parapet cap; no dark roof slab
    for i,hh in enumerate((4.75,4.45,4.9,4.5)):  # stepped parapet blocks, front wing
        s.box(U0+1.5+i*6.2,U0+5.2+i*6.2,V1-0.35,V1+0.18,4.15,hh,mat='wall')
    s.box(U0,U0+5.4,V1-1.1,V1+0.9,0,3.35,mat='wall')  # projecting front room, irregular plan
    s.box(U0-0.15,U0+5.55,V1-1.25,V1+1.05,3.35,3.72,mat='wall')
    s.box(CX0,CX1,CY0,CY1,0,0.1,mat='trim')  # courtyard floor, open to sky
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.35,0.95,2.9)
    s.win(F,0.5,1.3,0.15,2.9,'door')
    s.win(F,0.055,1.35,1.15,2.5,'disc')  # circular garage-conversion window, full scale
    for t in (0.2,0.5,0.8):
        s.win(Lf,t,1.25,0.95,2.9); s.win(Rt,t,1.25,0.95,2.9); s.win(Bk,t,1.25,0.95,2.9)
    for t in (0.25,0.5,0.75):  # courtyard-facing openings
        s.win(((CX0,CY1),(CX1,CY1)),t,1.2,0.95,2.85)
        s.win(((CX1,CY0),(CX0,CY0)),t,1.2,0.95,2.85)
    s.box(U1-3.2,U1,V0+2,V1-2,0,0.32,mat='trim')  # west portal stone floor
    s.box(U1-3.45,U1+0.15,V0+1.85,V1-1.85,3.15,3.45,mat='roof')  # portal roof
    for i in range(5): s.column(U1-0.4,V0+2.8+i*(D-5.6)/4,0.32,3.15,0.15)  # portal posts
    for i in range(10): s.box(U0+2+i*(W-4)/9-0.13,U0+2+i*(W-4)/9+0.13,V1-0.1,V1+0.7,3.5,3.78,mat='accent')  # projecting vigas
    s.band(U0,U1,CY1,V1,3.85,4.18,mat='trim',off=0.08)
    for cu,cv in ((OU-8,OV+6),(OU-2.5,OV-6),(OU+3,OV+6),(OU+8.5,OV-6)):
        s.chimney(cu,cv,4.35,5.6,0.6,mat='wall')  # four fireplaces, on the wings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story flat parapet from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
