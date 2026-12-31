#!/usr/bin/env python3
"""Bonita Store (98000172), 1 mi. NW of jct. of AZ 266 and Arizona Industrial School Rd., Bonita.
Evidence: 1882 tall one-story adobe store 75.5x25.5ft, ceiling 16ft, false-brick siding over adobe, impressed metal false facade, side-gable roof wood shingle later tin, porch extension under extended roof, east addition; text Section 7 + historic photo viewed.
MATCH: chosen GERS 3399436b-308c-4bb5-aa17-5ff946feeba6 score 52.8 dist 12.2m area 254.1m2 name 'Bonita Store'. footprint larger than form dims (porch/addition)
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=28.2m at 61.2deg, v=9.0m, front +u short end (street side inferred).
Stage-5 fix: modelled at documented 75.5x25.5 ft; full-height impressed-metal false facade with sign band and storefront bays, porch columns under extended roof attached, lower east addition. Modelled block 23.0x7.8 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="98000172"; NAME='Bonita Store'; GERS="3399436b-308c-4bb5-aa17-5ff946feeba6"
ANG=61.2; EAVE=5.6; TOTAL=7.4; W=23.01; D=7.77  # modelled dims (stage-5), footprint bbox 28.2x9.0 m
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.5, 0.44, 0.38, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="adobe"
ANCHOR=(-109.96942484,32.58955688)
FOOTPRINTS=[{'gersId': '3399436b-308c-4bb5-aa17-5ff946feeba6', 'version': 1, 'outline': [[-109.9693332, 32.5896306], [-109.9694178, 32.5896695], [-109.9695623, 32.5894463], [-109.9694777, 32.5894074], [-109.9693332, 32.5896306]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000543b1e8e097e5bc045dcf703794b404042caf4f00a7e5bc06ef9484a7a4b4040d07b084f0d7e5bc0c59ff2f9724b4040e2ec31ec0b7e5bc09c82a1b3714b4040543b1e8e097e5bc045dcf703794b4040",-109.96942484,32.58955688)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-2.82; CV=0.90  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U1,V0),(U1,V1)); Bk=((U0,V1),(U0,V0)); Lf=((U0,V0),(U1,V0)); Rt=((U1,V1),(U0,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.win(Lf,0.167,0.95,1.5,4.4)
    s.win(Lf,0.333,0.95,1.5,4.4)
    s.win(Lf,0.500,0.95,1.5,4.4)
    s.win(Lf,0.667,0.95,1.5,4.4)
    s.win(Lf,0.833,0.95,1.5,4.4)
    s.win(Rt,0.167,0.95,1.5,4.4)
    s.win(Rt,0.333,0.95,1.5,4.4)
    s.win(Rt,0.500,0.95,1.5,4.4)
    s.win(Rt,0.667,0.95,1.5,4.4)
    s.win(Rt,0.833,0.95,1.5,4.4)
    s.win(Bk,0.500,0.95,1.5,4.4)
    s.box(U1-0.22,U1+0.28,V0-0.25,V1+0.25,0,8.55,mat='trim')  # full-height impressed-metal false facade
    s.box(U1-0.3,U1+0.38,V0-0.38,V1+0.38,8.55,8.85,mat='roof')  # false-facade cornice
    s.box(U1+0.28,U1+0.44,CV-2.7,CV+2.7,6.15,7.35,mat='accent')  # sign band on false facade, lettering not modelled
    s.win(((U1+0.28,V0),(U1+0.28,V1)),0.200,1.9,0.7,4.15)
    s.win(((U1+0.28,V0),(U1+0.28,V1)),0.800,1.9,0.7,4.15)
    s.win(((U1+0.28,V0),(U1+0.28,V1)),0.5,1.8,0.1,3.6,'door')  # storefront entry
    s.roof_shed_u(U1+0.28,U1+2.75,V0-0.2,V1+0.2,4.72,4.32,over=0.18)  # porch under extended roof, attached to false facade
    s.column(U1+2.48,-2.45,0,4.36,0.11)  # porch post under extended roof edge
    s.column(U1+2.48,0.90,0,4.36,0.11)  # porch post under extended roof edge
    s.column(U1+2.48,4.25,0,4.36,0.11)  # porch post under extended roof edge
    s.box(U0-4.2,U0,CV-3.1,CV+3.1,0,3.9,mat='wall')  # lower east addition
    s.roof_shed_u(U0-4.2,U0,CV-3.1,CV+3.1,3.75,4.25)
    s.steps(((U1+0.28,V0),(U1+0.28,V1)),0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 7.4m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
