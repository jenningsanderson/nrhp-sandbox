#!/usr/bin/env python3
"""Lamerton House (97000613), , Enid.
Evidence: 1929-30 Tudor Revival, documented 92x41.5ft: steep side-gable roof, central cross gable over entry porch, tall stepped limestone chimneys, casement groups, dormers, end porch to 1.5-story wing. Photos viewed (north, SE).
MATCH: score 38.9 dist 1.1m but footprint 237m2 vs documented 353m2; footprint_problem too-small, identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (26.0m at 167.9deg), v depth 10.3m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000613"; NAME='Lamerton House'; GERS="dae2cca5-3239-472f-b470-9fa3372373be"
ANG=167.92; EAVE=7.6; TOTAL=11.8; W=26.0; D=10.3
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.4, 0.34, 0.3, 1]; ACCENT=[0.82, 0.76, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-97.8951280375, 36.3866783)
FOOTPRINTS=[{'gersId': "dae2cca5-3239-472f-b470-9fa3372373be", 'version': 1, 'outline': [[-97.8952058, 36.3867124], [-97.8952632, 36.3867223], [-97.8952807, 36.3866572], [-97.8950598, 36.3866188], [-97.895053, 36.3866443], [-97.8949904, 36.3866334], [-97.8949727, 36.3866994], [-97.8951987, 36.3867386], [-97.8952058, 36.3867124]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000218c440d4b7958c0957abbca7f314240fd5305fe4b7958c02491c71d803142405ccf6b474c7958c0a861aefb7d314240b73de6a8487958c067028fb97c314240f3cb608c487958c0a8d7778f7d314240f98ed085477958c0494508347d3142400554933b477958c00031ae5d7f314240fdfa7cef4a7958c0e88c83a680314240218c440d4b7958c0957abbca7f314240",-97.8951280375,36.3866783)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')
    s.walls(-4,4,D2-1,D2+2.4,0,7.2); s.roof_gable(-4,4,D2-1,D2+2.4,7.2,11.0,axis='v')
    # Stage 2: openings/features
    s.win(F,0.14,1.8,1.2,3.2,'rect')
    s.win(F,0.3,1.8,1.2,3.2,'rect')
    s.win(F,0.7,1.8,1.2,3.2,'rect')
    s.win(F,0.86,1.8,1.2,3.2,'rect')
    s.win(F,0.14,1.7,4.6,6.8,'rect')
    s.win(F,0.3,1.7,4.6,6.8,'rect')
    s.win(F,0.5,1.7,4.6,6.8,'rect')
    s.win(F,0.7,1.7,4.6,6.8,'rect')
    s.win(F,0.86,1.7,4.6,6.8,'rect')
    s.win(F,0.5,1.8,0.2,3.2,'door')
    s.win(Bk,0.2,1.7,4.6,6.8,'rect')
    s.win(Bk,0.4,1.7,4.6,6.8,'rect')
    s.win(Bk,0.6,1.7,4.6,6.8,'rect')
    s.win(Bk,0.8,1.7,4.6,6.8,'rect')
    s.win(Lf,0.4,1.5,1.2,3.2,'rect')
    s.win(Lf,0.7,1.5,1.2,3.2,'rect')
    s.win(Rt,0.4,1.5,4.6,6.8,'rect')
    s.win(Rt,0.7,1.5,4.6,6.8,'rect')
    # Stage 3: materials/refinement
    s.chimney(-6.5,0,9.4,13.0,1.2); s.chimney(6.5,0,9.4,13.0,1.2)
    s.dormer(-9,-3.2,'N',7.9,w=1.6,h=1.5,depth=1.5); s.dormer(9,-3.2,'N',7.9,w=1.6,h=1.5,depth=1.5)
    s.box(-2.4,2.4,D2+1.2,D2+3.4,3.4,3.7,mat='roof')  # entry porch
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
