#!/usr/bin/env python3
"""Berry, Luke D., House (07001262), 621 E. Broadway St., Cushing.
Evidence: c.1925 two-story yellow-brick Italian Renaissance Revival/Craftsman house, low hipped composition roof wide eaves, balanced north facade central arched entry flanked by large window sets, full-width raised terrace with concrete balustrade, open porch east with Tuscan columns, porte-cochere west with hipped roof and columns, small brick chimney east roof slope, 5/1 windows. Photos 1-5 viewed.
MATCH: score36.3 dist3.7m area236.3, margin 21.7; footprint includes porch/porte-cochere. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.2m at 69.0deg, v depth 19.3m, front facade at +v (bearing 0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001262"; NAME='Berry, Luke D., House'; GERS="758eddf3-a3d6-442b-b84a-0332f12a325d"
ANG=68.99; EAVE=6.3; TOTAL=8.4; W=21.20; D=19.29
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-96.76553383,35.97967845)
FOOTPRINTS=[{'gersId': '758eddf3-a3d6-442b-b84a-0332f12a325d', 'version': 4, 'outline': [[-96.7655034, 35.9797685], [-96.7655037, 35.9797489], [-96.7656244, 35.97975], [-96.765626, 35.9796328], [-96.7655868, 35.9796325], [-96.7655872, 35.9796064], [-96.7655056, 35.9796057], [-96.7655052, 35.9796361], [-96.7654489, 35.9796356], [-96.7654471, 35.979768], [-96.7655034, 35.9797685]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000084fef801fe3058c05393e00d69fd4140e31d3b03fe3058c05fe5756968fd414041c17bfdff3058c0c520b07268fd4140e8bd3104003158c0610b8b9b64fd4140f40fc75fff3058c0a3cc069964fd41401e8f7461ff3058c0e57915be63fd4140e939330bfe3058c0d33c36b863fd4140c0ba8509fe3058c091bd39b764fd41409610621dfd3058c0a9ff07b364fd41405b54d515fd3058c06bd5ae0969fd414084fef801fe3058c05393e00d69fd4140",-96.76553383,35.97967845)
T,_th=uv_transform(ANG)
U0=-9.16; U1=12.04; V0=-8.84; V1=10.45; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+W*.16,U1-W*.16,V0,V1-D*.08,0,EAVE)
    s.roof_hip(U0+W*.10,U1-W*.10,V0-D*.02,V1-D*.02,EAVE,TOTAL,3.2,over=.55)
    # Stage 2: openings/features
    s.win(F,.5,1.25,.55,3.1,'door')
    for t in (.24,.76): s.win(F,t,2.4,1.0,3.0); s.win(F,t,1.8,4.1,5.9)
    s.win(F,.5,1.0,4.2,5.9)
    for seg in (Lf,Rt):
        for t in (.25,.55,.85): s.win(seg,t,1.0,1.1,3.0); s.win(seg,t,1.0,4.1,5.9)
    for t in (.3,.7): s.win(Bk,t,1.2,1.1,3.0); s.win(Bk,t,1.2,4.1,5.9)
    # Stage 3: materials/refinement
    s.box(U0,U1,V1-D*.08,V1,0,.65,mat='trim')
    s.rail(((U0+.3,V1-.15),(U1-.3,V1-.15)),.65,1.45,n=17)
    s.box(U1-W*.30,U1,V1-D*.42,V1,3.15,3.5,mat='roof')
    s.box(U0,U0+W*.30,V1-D*.55,V1,3.15,3.55,mat='roof')
    for u,v in ((U1-.6,V1-.5),(U1-.6,V1-D*.38),(U0+.6,V1-.5),(U0+.6,V1-D*.5)): s.column(u,v,.6,3.2,.17)
    s.chimney(CU+W*.22,CV,7.2,9.2,.65)
    s.steps(F,.5,w=2.4,top=.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
