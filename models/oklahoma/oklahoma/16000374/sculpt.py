#!/usr/bin/env python3
"""Sunshine Cleaners (16000374), 1002 NW. 1st St., Oklahoma City.
Evidence: 1929 Art Deco Sunshine Cleaners, buff brick one/two-story, symmetrical eight-bay north facade (two-story portion), pilasters with cast-stone base/cap, boarded windows, 1953 drive-thru bays and iconic SUNSHINE CLEANERS neon sign. Nomination photo viewed: long buff-brick block, sign on roof east.
MATCH: chosen GERS 01aba5c1-97aa-4dcb-9184-40116904bc80 v2, score 90.0, dist 0.0m, area 1293m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 74.1 over next candidate. awaiting judge; sign lettering not modelled
Frame: u axis 89.7deg from east, model 42.5x31.1m centred (0.2,-0.1) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000374"; NAME='Sunshine Cleaners'; GERS="01aba5c1-97aa-4dcb-9184-40116904bc80"
ANG=89.68; EAVE=8.6; TOTAL=10.6; W=42.46; D=31.13; CU=0.19; CV=-0.13
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.75, 0.3, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-97.52913475,35.46862450)
FOOTPRINTS=[{'gersId': '01aba5c1-97aa-4dcb-9184-40116904bc80', 'version': 2, 'outline': [[-97.5289661, 35.468809], [-97.5293037, 35.468819], [-97.5293063, 35.4684349], [-97.5289629, 35.4684351], [-97.5289661, 35.468809]]}]
OUTLINE_UV=[[20.48, -15.18], [21.41, 15.44], [-21.04, 15.44], [-20.85, -15.7]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000550ca194da6158c00589edee01bc4140b749a01ce06158c0295fd04202bc414046048827e06158c00be7bfacf5bb414007133587da6158c035666daef5bb4140550ca194da6158c00589edee01bc4140",-97.52913475,35.46862450)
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
    s.walls(U0,U1,V0,V1,0,4.6); s.walls(U1-16,U1,V0,V1,4.6,EAVE); flat(U1-16,U1); s.box(U0,U1-16,V0,V1,4.3,4.6,mat='roof')
    # STAGE2
    bays(s,Rt,8,1.7,0.9,3.6); bays(s,((U1,V0),(U1,V1)),8,1.5,5.2,7.8)
    bays(s,F,7,1.6,1.0,3.6); bays(s,Bk,7,1.6,1.0,3.6); bays(s,Lf,6,1.6,1.0,3.6)
    s.win(Rt,0.62,3.4,0.1,3.8,'door')
    # STAGE3
    for i in range(9): s.box(U1,U1+0.25,V0+0.5+i*(D-1)/8-0.35,V0+0.5+i*(D-1)/8+0.35,0,8.6,mat='trim')
    s.box(U1-7,U1-1,CV+6,CV+9,8.6,10.6,mat='accent')  # neon sign block (lettering not modelled)
    s.band(U1-16,U1,V0,V1,8.0,8.6,mat='trim',off=0.09)
    # Stage 5 judge fix: sign/frieze band (lettering not modelled); pilaster/buttress strips at front corners and centre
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
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
