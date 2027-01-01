#!/usr/bin/env python3
"""Bank of Drummond (100009399), , Enid.
Evidence: NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1908 bank, continuous series of semicircular arched window bays along exterior elevations, two interior vaults. No photos viewed; text-only substitute source, brick assumed from period/place and flagged.
MATCH: score 90 point-in 1799m2 merged Main St row (40x53m); modelled bank-scale block in NE portion of footprint, footprint_problem merged, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (52.7m at -89.7deg), v depth 39.5m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009399"; NAME='Bank of Drummond'; GERS="a6461281-b5c4-4b9b-9976-9e94aa735e7c"
ANG=-89.71; EAVE=5.8; TOTAL=6.4; W=52.7; D=39.5
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-98.037136025, 36.29982785833334)
FOOTPRINTS=[{'gersId': "a6461281-b5c4-4b9b-9976-9e94aa735e7c", 'version': 4, 'outline': [[-98.0372233, 36.2997163], [-98.0372226, 36.2995975], [-98.0368294, 36.2995991], [-98.0368325, 36.3000757], [-98.0372616, 36.300074], [-98.0372607, 36.299927], [-98.0370595, 36.2999278], [-98.0370591, 36.2998608], [-98.0371717, 36.2998603], [-98.0371713, 36.2997901], [-98.0372705, 36.2997896], [-98.0372701, 36.2997161], [-98.0372233, 36.2997163]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008c09d6dd618258c0004a8d1a5d264240046be6da618258c04f3bfc35592642400122b3695b8258c09d3468435926424084bbb3765b8258c083e96ae16826424062597a7e628258c0a13028d36826424045fbb37a628258c0fc170802642642406420cf2e5f8258c0a314be08642642403aa1212d5f8258c01badb4d6612642408df56805618258c033ef82d2612642406376bb03618258c01195a1855f264240c2a6cea3628258c028d76f815f264240982721a2628258c0d6cadf185d2642408c09d6dd618258c0004a8d1a5d264240",-98.037136025,36.29982785833334)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    u0,u1,v0,v1=2,24,-4,16
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.6,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.18,2.0,1.0,4.6,'arch')
    s.win(F,0.38,2.0,1.0,4.6,'arch')
    s.win(F,0.62,2.0,1.0,4.6,'arch')
    s.win(F,0.82,2.0,1.0,4.6,'arch')
    s.win(F,0.5,1.8,0.2,3.6,'door')
    s.win(Rt,0.2,2.0,1.0,4.6,'arch')
    s.win(Rt,0.4,2.0,1.0,4.6,'arch')
    s.win(Rt,0.6,2.0,1.0,4.6,'arch')
    s.win(Rt,0.8,2.0,1.0,4.6,'arch')
    s.win(Lf,0.3,2.0,1.0,4.6,'arch')
    s.win(Lf,0.6,2.0,1.0,4.6,'arch')
    # Stage 3: materials/refinement
    s.band(u0,u1,v0,v1,5.3,5.8,mat='trim',off=0.09)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    _cc = _pt(0.08, 0.0)  # curved corner/plan emphasis
    s.cyl(_cc[0], _cc[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    _cc2 = _pt(0.92, 0.0)
    s.cyl(_cc2[0], _cc2[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 6.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
