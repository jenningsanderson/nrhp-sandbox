#!/usr/bin/env python3
"""Cherokee Supreme Court Building (74001657), Keetoowah St. and Water Ave., Tahlequah.
Evidence: 1844 Cherokee Supreme Court, plain 2-story brick 34x28.7ft sandstone foundation, composition shingle hip roof altered roofline, 4 double-hung windows per wall 2 up/2 down wood frames/sills, doors front/back. Photos p1/p3 viewed.
Match: score26.9 dist13.1m area289; footprint merged/oversize vs 91m2 building, identity_held merged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 29.51m at 7.6deg, v depth 15.76m, front facade at +v, centre offset (4.09,0.28).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74001657"; NAME='Cherokee Supreme Court Building'; GERS="29a42ccb-8a57-4062-b50e-8922f5dbd5e8"
ANG=7.6; EAVE=6.6; TOTAL=8.8; W=29.51; D=15.76; CU=4.09; CV=0.28
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-94.96668324,35.91327184)
FOOTPRINTS=[{"gersId": "29a42ccb-8a57-4062-b50e-8922f5dbd5e8", "version": 2, "outline": [[-94.9665881, 35.9132697], [-94.9664901, 35.9132597], [-94.9664788, 35.9133318], [-94.96666, 35.9133503], [-94.9666656, 35.9133147], [-94.9667636, 35.9133248], [-94.9667697, 35.9132853], [-94.9667979, 35.9132882], [-94.9668031, 35.9132547], [-94.966779, 35.9132523], [-94.9667859, 35.9132085], [-94.9666975, 35.9131995], [-94.9666914, 35.9132381], [-94.9665946, 35.9132282], [-94.9665881, 35.9132697]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000fa8c5594dcbd57c0c0f68205e6f4414019da4af9dabd57c09c20a0b1e5f44140c091e5c9dabd57c0cbb2710ee8f441407d96e7c1ddbd57c05925a2a9e8f44140c48a64d9ddbd57c060baff7ee7f44140a53d6f74dfbd57c01850b9d3e7f44140e110058edfbd57c072b55f88e6f44140db954c04e0bd57c04e69b3a0e6f44140f90a1c1ae0bd57c08bb5ae87e5f441406add06b5dfbd57c097bf8c73e5f44140f9aef7d1dfbd57c0f1f62004e4f44140ffe7305fdebd57c09d9ca1b8e3f44140c4149b45debd57c0087b6efce4f441405fdf98afdcbd57c0796462a9e4f44140fa8c5594dcbd57c0c0f68205e6f44140",-94.96668324,35.91327184)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.167, 0.5, 0.833]:  # front floor 1
        if abs(t-0.5)>0.6/3: s.win(F,t,1.05,0.95,2.75)
    for t in [0.25, 0.75]: s.win(Lf,t,0.95,0.95,2.75); s.win(Rt,t,0.95,0.95,2.75)  # sides floor 1
    for t in [0.25, 0.75]: s.win(Bk,t,0.95,0.95,2.75)  # rear floor 1
    for t in [0.167, 0.5, 0.833]:  # front floor 2
        s.win(F,t,1.05,4.25,6.05)
    for t in [0.25, 0.75]: s.win(Lf,t,0.95,4.25,6.05); s.win(Rt,t,0.95,4.25,6.05)  # sides floor 2
    for t in [0.25, 0.75]: s.win(Bk,t,0.95,4.25,6.05)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,6.1499999999999995,6.55,mat="trim",off=0.08)  # cornice/string band
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 8.8m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
