#!/usr/bin/env python3
"""Arizona Bank and Trust (87002557), 429 Main, Safford.
Evidence: 1920 Neo-Classical Revival commercial, brick 30x90ft, flat roof flat parapet, terra-cotta engaged columns and entablature, three-bay storefront, second-story windows with terra-cotta trim; form+photo viewed (Text not digitized).
MATCH: chosen GERS 96bf5f98-629f-4040-82a8-312560b7aa75 score 63.1 dist 1.9m area 283.7m2 name '5th and Main Professional Suites'. current name 5th and Main Professional Suites at NRHP point
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=30.4m at -89.6deg, v=9.4m, front +u short end (street side inferred).
Stage-5 fix: three-bay storefront with terra-cotta engaged columns and entablature on modelled front wall; upper windows regularised. Modelled block 30.4x9.4 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002557"; NAME='Arizona Bank and Trust'; GERS="96bf5f98-629f-4040-82a8-312560b7aa75"
ANG=-89.6; EAVE=7.6; TOTAL=8.3; W=30.40; D=9.40  # modelled dims (stage-5), footprint bbox 30.4x9.4 m
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71234860,32.83304784)
FOOTPRINTS=[{'gersId': '96bf5f98-629f-4040-82a8-312560b7aa75', 'version': 2, 'outline': [[-109.7123895, 32.8331576], [-109.7123871, 32.8328829], [-109.7122876, 32.8328831], [-109.7122893, 32.833158], [-109.7123895, 32.8331576]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e22021ca976d5bc0f93482e8a46a4040e82510c0976d5bc0e67228e89b6a40402ad6ba1e966d5bc00ff2d5e99b6a40409b32dc25966d5bc04c33ddeba46a4040e22021ca976d5bc0f93482e8a46a4040",-109.71234860,32.83304784)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=3.05; CV=0.95  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U1,V0),(U1,V1)); Bk=((U0,V1),(U0,V0)); Lf=((U0,V0),(U1,V0)); Rt=((U1,V1),(U0,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.12,U1+0.12,V0-0.12,V1+0.12,EAVE,EAVE+0.32,mat='roof')  # flat roof cap, not a slab storey
    s.band(U0,U1,V0,V1,EAVE+0.32,TOTAL,mat='trim',off=0.1)  # parapet
    s.win(F,0.180,2.0,0.45,3.25)
    s.win(F,0.820,2.0,0.45,3.25)
    s.win(F,0.5,1.7,0.1,3.1,'door')  # central storefront entry
    s.win(F,0.180,1.25,4.65,6.95)
    s.win(F,0.500,1.25,4.65,6.95)
    s.win(F,0.820,1.25,4.65,6.95)
    s.column(U1+0.22,-3.40,0,3.55,0.24,mat='trim')  # terra-cotta engaged column at modelled front wall
    s.column(U1+0.22,-0.67,0,3.55,0.24,mat='trim')  # terra-cotta engaged column at modelled front wall
    s.column(U1+0.22,2.57,0,3.55,0.24,mat='trim')  # terra-cotta engaged column at modelled front wall
    s.column(U1+0.22,5.30,0,3.55,0.24,mat='trim')  # terra-cotta engaged column at modelled front wall
    s.box(U1-0.05,U1+0.42,V0,V1,3.55,4.15,mat='trim')  # terra-cotta entablature over storefront
    s.band(U0,U1,V0,V1,7.05,7.6,mat='trim',off=0.14)  # cornice under parapet
    s.win(Lf,0.143,0.95,0.95,2.85)
    s.win(Lf,0.143,0.95,4.05,5.9)
    s.win(Lf,0.286,0.95,0.95,2.85)
    s.win(Lf,0.286,0.95,4.05,5.9)
    s.win(Lf,0.429,0.95,0.95,2.85)
    s.win(Lf,0.429,0.95,4.05,5.9)
    s.win(Lf,0.571,0.95,0.95,2.85)
    s.win(Lf,0.571,0.95,4.05,5.9)
    s.win(Lf,0.714,0.95,0.95,2.85)
    s.win(Lf,0.714,0.95,4.05,5.9)
    s.win(Lf,0.857,0.95,0.95,2.85)
    s.win(Lf,0.857,0.95,4.05,5.9)
    s.win(Rt,0.143,0.95,0.95,2.85)
    s.win(Rt,0.143,0.95,4.05,5.9)
    s.win(Rt,0.286,0.95,0.95,2.85)
    s.win(Rt,0.286,0.95,4.05,5.9)
    s.win(Rt,0.429,0.95,0.95,2.85)
    s.win(Rt,0.429,0.95,4.05,5.9)
    s.win(Rt,0.571,0.95,0.95,2.85)
    s.win(Rt,0.571,0.95,4.05,5.9)
    s.win(Rt,0.714,0.95,0.95,2.85)
    s.win(Rt,0.714,0.95,4.05,5.9)
    s.win(Rt,0.857,0.95,0.95,2.85)
    s.win(Rt,0.857,0.95,4.05,5.9)
    s.win(Bk,0.333,0.95,0.95,2.85)
    s.win(Bk,0.333,0.95,4.05,5.9)
    s.win(Bk,0.667,0.95,0.95,2.85)
    s.win(Bk,0.667,0.95,4.05,5.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
