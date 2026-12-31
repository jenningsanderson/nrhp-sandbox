#!/usr/bin/env python3
"""Tansill, Rober Weems and Mary E., House (02001111), 1612 N. Guadalupe St., Carlsbad.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (south main facade). Tansill House c.1898 1.5-story wood-frame cross-gabled, cross-axial plan intersecting gables each elevation, white coursed wood shingles, composition roof, exposed rafter ends, south principal facade west open porch wrapping west + east glassed solarium casement band, entry panel/half-glass door sidelights, south gable diamond casements, east gable 16-light casements sunburst, attached north summer kitchen, outbuildings excluded.
MATCH: Score 37.6 (>=34), 340m2 residential/house footprint 2.4m from point; trace merged porch/solarium/summer kitchen. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 21.0x16.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02001111"; NAME='Tansill, Rober Weems and Mary E., House'; GERS="59ccd25d-5e20-4e4f-81a2-3d11e990fd49"
ANG=180; EAVE=4.1; TOTAL=7.8; W=21.0; D=16.0
OU=0.0; OV=0.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="shingle-wall"
ANCHOR=(-104.23180027142858,32.44925571428571)
FOOTPRINTS=[
 {'gersId': '59ccd25d-5e20-4e4f-81a2-3d11e990fd49', 'version': 2, 'outline': [[-104.2316753, 32.4492548], [-104.2318271, 32.4493894], [-104.2318958, 32.4493342], [-104.2318234, 32.4492699], [-104.2318493, 32.449249], [-104.2318539, 32.4491493], [-104.2316771, 32.4491434]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000a032a3c4d30e5ac017c9682e81394040e6345541d60e5ac0a4158497853940401b457b61d70e5ac0b7fc76c883394040a45cd031d60e5ac0e1c913ad813940406e46729ed60e5ac05f61c1fd80394040ce7cbdb1d60e5ac0ba4269b97d394040dbee2fccd30e5ac06c1beb877d394040a032a3c4d30e5ac017c9682e81394040",-104.23180027142858,32.44925571428571)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+2,U1-2,V0+2,V1-2.2,0,EAVE)
    s.roof_gable(U0+2,U1-2,V0+2,V1-2.2,EAVE,TOTAL,axis='u',over=0.5)
    s.roof_gable(OU-3.6,OU+3.6,V0+2,V1-2.2,EAVE-0.5,TOTAL-0.9,axis='v',over=0.45)
    s.box(U0,OU+0.3,V1-2.2,V1,0,0.4,mat='trim')  # open west porch floor (was solid)
    s.box(OU+0.3,U1,V1-2.2,V1,0,0.8,mat='wall')  # east solarium base
    s.box(OU+0.3,U1,V1-0.55,V1-0.2,0.8,2.95,mat='accent')  # solarium glazed casement band, dark glass
    CF=((U0+2,V1-2.2),(U1-2,V1-2.2))
    s.win(CF,0.5,1.25,0.2,2.85,'door')
    for cu in (OU+1.6,OU+3.6,OU+5.6,OU+7.6,U1-0.5): s.column(cu,V1-0.38,0.8,3.2,0.07)  # solarium mullions
    for t in (0.12,0.28): s.win(CF,t,1.0,1.05,2.8)
    for t in (0.42,0.5,0.58): s.win(CF,t,0.75,4.9,6.1)
    Lf=((U0+2,V0+2),(U0+2,V1-2.2)); Rt=((U1-2,V1-2.2),(U1-2,V0+2)); Bk=((U1-2,V0+2),(U0+2,V0+2))
    for t in (0.3,0.55,0.8):
        s.win(Lf,t,1.0,1.05,2.8); s.win(Rt,t,1.0,1.05,2.8); s.win(Bk,t,1.0,1.05,2.8)
    s.win(Lf,0.5,1.7,5.0,6.45); s.win(Rt,0.5,1.7,5.0,6.45)  # 16-light gable casements with sunburst
    s.win(CF,0.5,0.65,5.55,6.25,'disc')  # south-gable diamond casement
    for i in range(5): s.column(U0+0.8+i*(W/2-1)/4,V1-0.35,0,3.2,0.11)
    s.box(U0-0.15,U1+0.15,V1-2.35,V1+0.15,3.2,3.55,mat='roof')  # porch + solarium roof
    s.rail(((U0+0.4,V1-0.35),(OU+0.1,V1-0.35)),0.45,1.3,n=11)
    s.brackets(CF,4.05,n=15)  # exposed rafter ends
    s.band(U0+2,U1-2,V0+2,V1-2.2,3.75,4.1,mat='trim',off=0.1)
    s.chimney(OU+4.5,OV,6.6,8.2,0.65,mat='wall')
    s.steps(F,0.5,w=2.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories cross-gabled from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
