#!/usr/bin/env python3
"""Sherman and Ross Block Building (03000196), 232-236 Main St., Montrose, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1910 two-story rectangular brick block 50x85ft double storefront central apartment entry awnings transoms, eight second windows name plaque sandstone sill, corbelled cornice crown caps vents.
MATCH: score90 point-in margin53; 590m2 vs 50x85ft 395m2 oversize merged flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -47.2deg, W=37.9m D=15.5m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000196"; NAME='Sherman and Ross Block Building'; GERS="784184c1-7577-4689-81ed-36490ca43cfd"
ANG=-47.2; EAVE=7.6; TOTAL=8.4; W=37.9; D=15.5; CU=-0.0; CV=0.0
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.74, 0.62, 1]; TEXTURE='brick'
ANCHOR=(-107.8778308,38.4782635)
FOOTPRINTS=[
 {'gersId': '784184c1-7577-4689-81ed-36490ca43cfd', 'version': 1, 'outline': [[-107.8777492, 38.4780907], [-107.8776178, 38.4781852], [-107.8779124, 38.4784363], [-107.8780438, 38.4783418], [-107.8777492, 38.4780907]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000C505FB0A2DF85AC0C9827813323D4340CC58D9E32AF85AC032B7312C353D43402FB07DB72FF85AC010DC92663D3D4340285D9FDE31F85AC0A7A7D94D3A3D4340C505FB0A2DF85AC0C9827813323D4340",-107.8778308,38.4782635)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=8; SB=5
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.8, 7.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.9,4.2,mat='trim',off=0.1)
    s.box(CU-6,CU-1,CV+D2,CV+D2+1.2,3.3,3.55,mat='accent'); s.box(CU+1,CU+6,CV+D2,CV+D2+1.2,3.3,3.55,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story commercial form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
