#!/usr/bin/env python3
"""Bryan County Courthouse (84002974), 4th Ave. and Evergreen St., Durant.
Evidence read/viewed: 1917 Bryan County Courthouse three-story approximately square cut-stone Second Renaissance/Neo-Classical Revival, rusticated ground floor prominent watertable, two pairs engaged Corinthian columns front rising 2nd-3rd floors, pilasters, projecting cornice wide entablature modillions all sides, flat roof balustrade south, wreath/shield over front door; photo shows monumental stone front, tall central windows, raised entry.
MATCH: REJECTED nearest cb7666fa (712 m2 dist 4.6 m unnamed) in favour of exact-name 'Bryan County Courthouse' 23f337de name-sim 1.00, 114.4 m from NRHP point, 1903 m2 merged courthouse complex; identity_held name-reassigned, footprint complex; model historic block within merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 68.2m at -16.8deg, v depth 36.0m, centre offset (3.53,-0.49) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002974"; NAME="Bryan County Courthouse"; GERS="23f337de-e818-40c1-8e81-5e3af2f845a4"
ANG=-16.8; EAVE=12.6; TOTAL=13.8; W=68.2; D=36.0; CU=3.53; CV=-0.49
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.42, 0.4, 0.37, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-96.37999677,33.99332265)
FOOTPRINTS=[
 {'gersId': '23f337de-e818-40c1-8e81-5e3af2f845a4', 'version': 1, 'outline': [[-96.380052, 33.993162], [-96.3799582, 33.9931386], [-96.379667, 33.9930733], [-96.3795691, 33.993328], [-96.3798656, 33.9933943], [-96.3798455, 33.9934497], [-96.3801604, 33.9935281], [-96.3801894, 33.9934479], [-96.3802882, 33.9934725], [-96.3803445, 33.9933172], [-96.3800246, 33.9932375], [-96.380052, 33.993162]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000e2b19fc5521858c0a2d0b2ee1fff404036b6323c511858c097b2672a1fff4040b517d1764c1858c0f103a1061dff40409ec431dc4a1858c0bd19355f25ff40400738ceb74f1858c033445f8b27ff4040190280634f1858c04adc195c29ff4040fe4e498c541858c01994c4ed2bff40404cd2eb05551858c0d363004d29ff4040808351a4561858c0d97c5c1b2aff4040aa2d7590571858c0f3469c0425ff40403b2bb352521858c095d4096822ff4040e2b19fc5521858c0a2d0b2ee1fff4040",-96.37999677,33.99332265)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    BU0,BU1=CU-11,CU+11; s.walls(BU0,BU1,V0,V0+24,0,EAVE); s.box(BU0,BU1,V0,V0+24,EAVE,EAVE+.35,mat='roof')
    s.walls(U0,U1,V0+24,V1,0,7.5); s.box(U0,U1,V0+24,V1,7.5,7.8,mat='roof')
    BF=((BU1,V0),(BU0,V0))
    for t in [.14,.30,.70,.86]:
     for h0,h1 in ((1.2,3.4),(5.0,7.8),(9.2,11.8)): s.win(BF,t,1.25,h0,h1)
    s.win(BF,.5,1.9,.3,3.8,'door'); s.win(BF,.5,1.5,5.0,11.8)
    for seg in (((BU0,V0),(BU0,V0+24)),((BU1,V0+24),(BU1,V0))):
     for t in [.2,.45,.7,.9]:
      for h0,h1 in ((5.0,7.8),(9.2,11.8)): s.win(seg,t,1.15,h0,h1)
    s.band(BU0,BU1,V0,V0+24,3.9,4.35,mat='trim',off=.1)
    s.band(BU0,BU1,V0,V0+24,12.05,12.65,mat='trim',off=.13)
    for u in (CU-3.4,CU-2.3,CU+2.3,CU+3.4): s.column(u,V0-.35,4.35,12.05,.3)
    s.box(CU-1.2,CU+1.2,V0-.22,V0,4.0,5.0,mat='accent')
    s.rail(((BU0+1,V0+.4),(BU1-1,V0+.4)),12.95,13.75,n=15)
    s.steps(((BU1,V0),(BU0,V0)),.5,w=4.0,top=.5,n=3)
    # stage-5 fix: engaged Corinthian columns, entablature/modillions, balustrade, wreath/shield
    for u in (CU-3.7,CU-2.15,CU+2.15,CU+3.7):
     s.column(u,V0-.62,4.3,12.1,.46); s.box(u-.62,u+.62,V0-.95,V0-.25,11.75,12.25,mat='trim'); s.box(u-.58,u+.58,V0-.9,V0-.3,4.15,4.6,mat='trim')
    s.box(BU0-.25,BU1+.25,V0-.55,V0+24.25,12.15,12.85,mat='trim')
    for u in [BU0+1+i*(BU1-BU0-2)/13 for i in range(14)]: s.box(u-.22,u+.22,V0-.62,V0-.18,11.8,12.2,mat='accent')
    s.rail(((BU0+.7,V0+.55),(BU1-.7,V0+.55)),12.9,13.9,n=21)
    s.win(BF,.5,1.25,4.05,5.15,'disc')
    s.band(BU0,BU1,V0,V0+24,.65,1.05,mat='accent',off=.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.6m/total 13.8m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
