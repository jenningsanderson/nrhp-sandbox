#!/usr/bin/env python3
"""Weather Service Building (78002255), 1923 Classen Blvd., Oklahoma City.
Evidence: Weather Service Building, two-story brick over basement, 36x45ft, formal full-width east porch with projecting centre portico, fluted columns supporting uncovered second-story deck with ornamental balustrade, white trim/cornice, flat roof with instruments, classic style, west side of Classen Blvd.
MATCH: chosen GERS b910b3d8-f079-4345-874c-0930d530f953 v2, score 25.2, dist 14.8m, area 221m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 14.8m'], margin -1.7 over next candidate. identity_held: chose 221m2 candidate 14.8m over merged 403m2 nearest by size convergence (36x45ft+porch). Awaiting judge.
Frame: u axis 0.4deg from east, model 16.8x15.9m centred (-2.0,-0.6) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002255"; NAME='Weather Service Building'; GERS="b910b3d8-f079-4345-874c-0930d530f953"
ANG=0.44; EAVE=8.2; TOTAL=9.0; W=16.80; D=15.95; CU=-2.02; CV=-0.55
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.56, 0.34, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.86, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.53178748,35.48989909)
FOOTPRINTS=[{'gersId': 'b910b3d8-f079-4345-874c-0930d530f953', 'version': 2, 'outline': [[-97.5317265, 35.4899576], [-97.5317432, 35.4899644], [-97.5317433, 35.4899665], [-97.531903, 35.4899655], [-97.5319023, 35.4898909], [-97.5318715, 35.4898911], [-97.5318709, 35.4898215], [-97.5317781, 35.489822], [-97.5317783, 35.4898486], [-97.5317427, 35.4898489], [-97.531743, 35.4898795], [-97.5317169, 35.4898741], [-97.5317176, 35.4899576], [-97.5317265, 35.4899576]]}]
OUTLINE_UV=[[5.58, 6.43], [4.07, 7.19], [4.06, 7.42], [-10.41, 7.42], [-10.41, -0.83], [-7.62, -0.83], [-7.63, -8.52], [0.79, -8.53], [0.79, -5.59], [4.02, -5.58], [4.02, -2.2], [6.38, -2.81], [6.38, 6.42]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000a9fa95ce076258c09c363eeeb6be4140b477a114086258c0251a4927b7be41407fd70c15086258c05bd1e638b7be41403c69e1b20a6258c08a558330b7be4140b3caf1af0a6258c0d30db9beb4be41402a8bc22e0a6258c0fd8c66c0b4be41406c4c3e2c0a6258c057b08d78b2be4140a80e03a7086258c03f6ebf7cb2be41403dced9a7086258c0e67ee25bb3be4140c0988812086258c0a4bd665eb3be414020b8ca13086258c08cbd175fb4be4140c10e52a6076258c02754cb31b4be414049ad41a9076258c09c363eeeb6be4140a9fa95ce076258c09c363eeeb6be4140",-97.53178748,35.48989909)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    for lv in (1.3,4.7): bays(s,Rt,4,1.1,lv,lv+2.0); bays(s,F,5,1.1,lv,lv+2.0); bays(s,Bk,5,1.1,lv,lv+2.0); bays(s,Lf,4,1.1,lv,lv+2.0)
    s.win(Rt,0.5,1.5,0.3,3.2,'door')
    # STAGE3
    s.box(U1,U1+2.6,V0+1,V1-1,3.55,3.85,mat='trim')
    for v in (V0+1.6,CV-2.4,CV+2.4,V1-1.6): s.column(U1+2.35,v,0.3,3.55,0.17)
    s.rail(((U1+2.55,V0+1),(U1+2.55,V1-1)),3.85,4.8,n=12)
    s.box(U1+2.6,U1+4.2,CV-2.6,CV+2.6,3.85,4.1,mat='trim')
    for v in (CV-2.3,CV+2.3): s.column(U1+4.0,v,0.3,3.85,0.19)
    s.band(U0,U1,V0,V1,7.6,8.2,mat='trim',off=0.1); s.steps(Rt,0.5,w=3.2,top=0.6,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
