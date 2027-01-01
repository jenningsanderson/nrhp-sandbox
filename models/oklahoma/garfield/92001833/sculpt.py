#!/usr/bin/env python3
"""Champlin, H. H., House (92001833), , Enid.
Evidence: 1939 Tudor Revival sandstone house, documented 149x55ft, steep side-gable slate roof with cross gables, tall decorated chimneys, oriel/bay windows, truncated castellated towers, entry porch. Photos viewed (east front, south).
MATCH: nearest 9.1m score 30.9, 718m2 vs documented 763m2; size converges, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (44.7m at 77.7deg), v depth 20.7m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001833"; NAME='Champlin, H. H., House'; GERS="3127152e-8bb5-4121-9fea-b84c4cfb05d5"
ANG=77.69; EAVE=7.8; TOTAL=12.4; W=44.7; D=20.7
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.38, 0.4, 0.46, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-97.89337626666666, 36.390370366666666)
FOOTPRINTS=[{'gersId': "3127152e-8bb5-4121-9fea-b84c4cfb05d5", 'version': 4, 'outline': [[-97.8932538, 36.3903809], [-97.8932781, 36.3903852], [-97.8932261, 36.3905757], [-97.8933962, 36.3906058], [-97.8934426, 36.3904359], [-97.8934733, 36.3904414], [-97.8934919, 36.3903734], [-97.893451, 36.3903661], [-97.8934937, 36.3902096], [-97.8933658, 36.390187], [-97.8933495, 36.3902467], [-97.8932932, 36.3902367], [-97.8932538, 36.3903809]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000c681fc112b7958c0d43d5700f8314240ea6ee8772b7958c0d46b6924f8314240c1dbcd9d2a7958c0600e7162fe314240b95741672d7958c06050f05eff3142409bf6de292e7958c098d7b6cdf931424059d6a2aa2e7958c09200dafbf93142406b6fa6f82e7958c03a1d6dc1f731424006651a4d2e7958c0c97b3084f7314240a62b33002f7958c0e94a5f63f23142405a97bfe72c7958c08429caa5f1314240789961a32c7958c09bef969af33142404fef3db72b7958c07819b446f3314240c681fc112b7958c0d43d5700f8314240",-97.89337626666666,36.390370366666666)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')
    s.walls(-9,-2,D2-1,D2+2.2,0,7.8); s.roof_gable(-9,-2,D2-1,D2+2.2,7.8,11.6,axis='v')
    s.walls(4,11,D2-1,D2+2.2,0,7.8); s.roof_gable(4,11,D2-1,D2+2.2,7.8,11.6,axis='v')
    # Stage 2: openings/features
    s.win(F,0.12,1.7,1.2,3.2,'rect')
    s.win(F,0.3,1.7,1.2,3.2,'rect')
    s.win(F,0.5,1.7,1.2,3.2,'rect')
    s.win(F,0.7,1.7,1.2,3.2,'rect')
    s.win(F,0.88,1.7,1.2,3.2,'rect')
    s.win(F,0.12,1.7,4.6,6.8,'rect')
    s.win(F,0.3,1.7,4.6,6.8,'rect')
    s.win(F,0.5,1.7,4.6,6.8,'rect')
    s.win(F,0.7,1.7,4.6,6.8,'rect')
    s.win(F,0.88,1.7,4.6,6.8,'rect')
    s.win(F,0.42,1.8,0.2,3.2,'door')
    s.win(Bk,0.2,1.7,4.6,6.8,'rect')
    s.win(Bk,0.4,1.7,4.6,6.8,'rect')
    s.win(Bk,0.6,1.7,4.6,6.8,'rect')
    s.win(Bk,0.8,1.7,4.6,6.8,'rect')
    s.win(Lf,0.35,1.6,1.2,3.2,'rect')
    s.win(Lf,0.65,1.6,1.2,3.2,'rect')
    s.win(Rt,0.35,1.6,4.6,6.8,'rect')
    s.win(Rt,0.65,1.6,4.6,6.8,'rect')
    # Stage 3: materials/refinement
    for u,v in ((-14,2),(-5.5,5),(7.5,5),(15,-2)): s.chimney(u,v,9.6,13.2,1.0)
    s.cyl(u0+2,v0+2,2.6,0,7.4,mat='wall',seg=8)  # truncated tower
    s.box(u0-0.6,u0+4.6,v0-0.6,v0+4.6,7.4,8.0,mat='trim')  # castellated parapet approx
    s.box(-2.5,1.5,D2,D2+2.4,3.3,3.6,mat='roof')  # entry porch
    # Stage 5 judge fix: documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry steps at central door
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
    for _t in (0.38, 0.62):  # documented porch/portico columns
        _p = _pt(_t, 1.45); s.column(_p[0], _p[1], 0, min(3.1, EAVE - 0.4), 0.14, mat='trim')
    _pa, _pb = _pt(0.33, 0.0), _pt(0.67, 1.75)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.1, EAVE - 0.4), min(3.38, EAVE - 0.12), mat='roof')  # porch/portico roof
    s.seg(*_sub(0.33, 0.67, 1.75), min(2.72, EAVE - 0.78), min(3.1, EAVE - 0.4), mat='trim', off=0.08)  # entablature/pediment band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 12.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
