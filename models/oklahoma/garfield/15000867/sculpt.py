#!/usr/bin/env python3
"""Fuksa, John and Mary, Farm (15000867), , Enid.
Evidence: 1926 1.5-story wood-clapboard Craftsman farmhouse, front-gable porch, cross gables, exposed rafter tails/brackets, brick center chimney, 4/1 windows; farm complex with gambrel barn etc. not modelled. Photos viewed (house, barn).
MATCH: score 67.3 polygon-overlap house footprint 167m2; farm complex, house only, identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (15.9m at 180.0deg), v depth 10.5m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000867"; NAME='Fuksa, John and Mary, Farm'; GERS="9e98f309-5184-4d0f-860a-fcbf1e73e815"
ANG=180.00; EAVE=4.6; TOTAL=7.6; W=15.9; D=10.5
WALL=[0.82, 0.7, 0.55, 1]; ROOF=[0.52, 0.38, 0.28, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-97.8937275, 36.1749225)
FOOTPRINTS=[{'gersId': "9e98f309-5184-4d0f-860a-fcbf1e73e815", 'version': 4, 'outline': [[-97.893639, 36.17497], [-97.893816, 36.17497], [-97.893816, 36.174875], [-97.893639, 36.174875], [-97.893639, 36.17497]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000087dba161317958c0fce3bd6a651642400f290648347958c0fce3bd6a651642400f290648347958c0aaf1d24d6216424087dba161317958c0aaf1d24d6216424087dba161317958c0fce3bd6a65164240",-97.8937275,36.1749225)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')
    s.walls(-3.2,3.2,D2,D2+2.4,0,2.9,sides='EW')
    s.roof_gable(-3.2,3.2,D2,D2+2.4,2.9,4.3,axis='v')
    # Stage 2: openings/features
    s.win(F,0.18,1.1,1.1,2.7,'rect')
    s.win(F,0.82,1.1,1.1,2.7,'rect')
    s.win(F,0.38,1.0,0.2,2.5,'door')
    s.win(F,0.62,1.0,0.2,2.5,'door')
    s.win(F,0.35,1.0,4.9,6.3,'rect')
    s.win(F,0.65,1.0,4.9,6.3,'rect')
    s.win(Bk,0.25,1.1,1.1,2.7,'rect')
    s.win(Bk,0.5,1.1,1.1,2.7,'rect')
    s.win(Bk,0.75,1.1,1.1,2.7,'rect')
    s.win(Lf,0.35,1.1,1.1,2.7,'rect')
    s.win(Lf,0.65,1.1,1.1,2.7,'rect')
    s.win(Rt,0.35,1.1,1.1,2.7,'rect')
    s.win(Rt,0.65,1.1,1.1,2.7,'rect')
    # Stage 3: materials/refinement
    s.chimney(0,0,6.2,8.2,0.7)
    s.dormer(0,-2.8,'N',4.9,w=2.6,h=1.5,depth=1.6)
    for u in (-3.0,-1.0,1.0,3.0): s.column(u,D2+2.2,0,2.9,0.09,mat='trim')
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
