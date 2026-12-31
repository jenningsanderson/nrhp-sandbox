#!/usr/bin/env python3
"""Love County Jail and Sheriff's Residence (07000916), 408 1/2 W. Chickasaw, Marietta.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1910 two-story cruciform-plan jail/sheriff residence designed to resemble a residence, painted panel-face concrete block, cross-hipped asphalt roof, cast-stone sills/keystone lintels, central projections with recessed corners on all facades, barred 1/1 windows (boarded first floor at nomination), shed-roof metal porches E and W entries, concrete-block chimney E wall. Photos 1-2 viewed (exterior + interior).
MATCH: Chosen named 'Love County Military Museum' footprint (score 12.7, 72 m from NRHP point, 222.5 m2, cruciform 16.8x18.0 m): nomination states the jail was converted to the Love County Military Museum. Explicitly rejected nearer ML fragments (43.9/98.7/126.1 m2 at 6.9-14.8 m) as pieces of/neighbours to the cruciform block, none matching plan or name. Identity confidence high by name+plan convergence despite point offset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.05m at -5.4deg, v depth 17.22m, front facade at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000916"; NAME="Love County Jail and Sheriff's Residence"; GERS="59716bda-1cd4-415c-9153-c50ac5b72de1"
ANG=-5.4; EAVE=7.0; TOTAL=9.3; W=17.05; D=17.22
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.16, 0.15, 0.14, 1]; TEXTURE="concrete"
ANCHOR=(-97.12140625833332,33.936796308333335)
FOOTPRINTS=[
 {'gersId': '59716bda-1cd4-415c-9153-c50ac5b72de1', 'version': 2, 'outline': [[-97.1213429, 33.9368683], [-97.1214467, 33.9368765], [-97.1214507, 33.9368415], [-97.1214941, 33.9368449], [-97.1215023, 33.9367737], [-97.12146, 33.9367704], [-97.1214656, 33.9367216], [-97.1213689, 33.9367139], [-97.1213646, 33.9367515], [-97.1213199, 33.936748], [-97.1213115, 33.9368213], [-97.1213479, 33.9368241], [-97.1213429, 33.9368683]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000084c60215c44758c05e94ea4cebf74040422d61c8c54758c00af2b391ebf74040e22428d9c54758c08e041a6ceaf740400c8a308fc64758c052769f88eaf74040e23895b1c64758c060a05a33e8f740406bf12900c64758c030eeab17e8f74040b2e5a617c64758c078ba4e7ee6f7404018101082c44758c0b41ab73de6f7404019f90670c44758c04e7d2079e7f74040a8b68ab4c34758c0f54bc45be7f740403d484f91c34758c01dd9a6c2e9f740400d7cfb29c44758c065cd23dae9f7404084c60215c44758c05e94ea4cebf74040",-97.12140625833332,33.936796308333335)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+3.2,W2-3.2,-D2,D2,0,EAVE); s.walls(-W2,W2,-D2+3.4,D2-3.4,0,EAVE)
    s.roof_hip(-W2+3.2,W2-3.2,-D2,D2,EAVE,TOTAL,3.2,over=0.4)
    s.roof_hip(-W2,W2,-D2+3.4,D2-3.4,EAVE,TOTAL-0.15,3.4,over=0.4)
    # Stage 2: openings/features
    for seg,ts in ((F,(0.36,0.5,0.64)),(Bk,(0.38,0.62))):
     for t in ts: s.win(seg,t,0.95,1.2,2.9); s.win(seg,t,0.95,4.1,5.9)
    for seg in (Lf,Rt):
     for t in (0.4,0.6): s.win(seg,t,0.95,1.2,2.9); s.win(seg,t,0.95,4.1,5.9)
    for u,v in ((-W2+1.6,D2-1.7),(W2-1.6,D2-1.7),(-W2+1.6,-D2+1.7),(W2-1.6,-D2+1.7)):
     pass
    s.win(F,0.14,0.85,4.1,5.9); s.win(F,0.86,0.85,4.1,5.9); s.win(Bk,0.14,0.85,1.2,2.9); s.win(Bk,0.86,0.85,4.1,5.9)
    s.win(Rt,0.16,1.15,0.15,2.8,'door'); s.win(Lf,0.84,1.15,0.15,2.8,'door')
    # Stage 3: materials/refinement
    s.band(-W2+3.2,W2-3.2,-D2,D2,3.35,3.55,mat='trim',off=0.06); s.band(-W2,W2,-D2+3.4,D2-3.4,3.35,3.55,mat='trim',off=0.06)
    s.roof_shed_u(W2-0.1,W2+1.5,-D2+1.2,-D2+4.2,3.15,2.75,over=0.1)
    s.roof_shed_u(-W2-1.5,-W2+0.1,D2-4.2,D2-1.2,2.75,3.15,over=0.1)
    s.chimney(W2-0.35,-D2+5.4,0,8.2,0.7)
    s.steps(Rt,0.16,w=1.8,top=0.45,n=3); s.steps(Lf,0.84,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.3m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
