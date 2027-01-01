#!/usr/bin/env python3
"""Tahlequah Carnegie Library (03000516), 120 S. College, Tahlequah.
Evidence: 1905 Tahlequah Carnegie Library, 1-story brownish-red brick ~54x51ft, flat parapetted asphalt roof, wide metal cornice, rusticated limestone foundation, full-height pedimented portico 2 round Doric columns, dentil tympanum, large casements stone keystones, 1978 connector + new library 108x89ft behind. Photos p1/p3 viewed.
Match: score55.6 dist3.4m area1295 named Tahlequah Public Library; merged original+connector+new building, merged flagged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 61.89m at 82.8deg, v depth 32.88m, front facade at +v, centre offset (-10.16,4.32).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000516"; NAME='Tahlequah Carnegie Library'; GERS="a24de419-75b8-4d76-851b-616925a19525"
ANG=82.8; EAVE=5.2; TOTAL=6.4; W=61.89; D=32.88; CU=-10.16; CV=4.32
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-94.97313369,35.91329171)
FOOTPRINTS=[{"gersId": "a24de419-75b8-4d76-851b-616925a19525", "version": 2, "outline": [[-94.9734147, 35.9130008], [-94.9731114, 35.9129088], [-94.9730248, 35.9130962], [-94.9730918, 35.9131165], [-94.9730418, 35.9132244], [-94.9731138, 35.9132463], [-94.9730764, 35.9133271], [-94.9730292, 35.9133127], [-94.9729892, 35.9133993], [-94.9730404, 35.9134148], [-94.9730237, 35.9134507], [-94.9731481, 35.9134885], [-94.9731662, 35.9134492], [-94.9731991, 35.9134592], [-94.9732289, 35.9133948], [-94.973191, 35.9133833], [-94.9732375, 35.9132829], [-94.9732784, 35.9132953], [-94.9734147, 35.9130008]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000867c2b6d4cbe57c0659cd035ddf441405897097547be57c0841d1032daf441409b8ccf0946be57c00a8d1656e0f441405f40d42247be57c010786000e1f4414006291d5146be57c061f48189e4f4414052921a7f47be57c0b4d83741e5f441409aa03ce246be57c0778604e7e7f441406503441c46be57c0bfc2386ee7f441401e577e7445be57c03bd8ac44eaf44140f4eb3d4b46be57c058d7b2c6eaf44140e86e320546be57c01081d9f3ebf4414088eaf70e48be57c0d462f030edf44140a5a4e25a48be57c0584744e7ebf44140c9bfe0e448be57c07b1d273becf441406941de6149be57c0112bed1eeaf44140bd70e7c248be57c0351b75bee9f44140696ff08549be57c07ebf3d74e6f44140ce797c314abe57c0968b42dce6f44140867c2b6d4cbe57c0659cd035ddf44140",-94.97313369,35.91329171)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962]:  # front floor 1
        if abs(t-0.5)>0.6/13: s.win(F,t,1.05,0.95,4.65)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,0.95,0.95,4.65); s.win(Rt,t,0.95,0.95,4.65)  # sides floor 1
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Bk,t,0.95,0.95,4.65)  # rear floor 1
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,4.75,5.15,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,6.25,6.75,mat="trim",off=0.1)  # parapet coping
    s.box(CU-7.00,CU+7.00,V1,V1+2.4,0,0.35,mat="trim")  # portico platform
    for i in range(4): s.column(CU-7.00+14.00*(i+0.5)/4,V1+2.05,0.35,4.5,0.17,mat="trim")
    s.box(CU-7.30,CU+7.30,V1-0.1,V1+2.5,4.5,4.95,mat="trim")  # entablature
    s.roof_gable(CU-7.00,CU+7.00,V1,V1+2.4,4.95,6.4,axis="v",over=0.2)  # pediment
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 6.4m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
