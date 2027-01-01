#!/usr/bin/env python3
"""Oklahoma County Home for Girls (78002248), 6300 N. Western Ave., Oklahoma City.
Evidence: 1928 Oklahoma County Home for Girls (Blinn House), two-story mottled orange/brown brick rectangle ~40x60ft over basement, white trim, traditional front (west, Western Ave) and side porches, plain upper-middle-class house form; separate stone Shelter Office not modelled.
MATCH: chosen GERS 10925f2a-02c6-41d4-b696-bc3f9652fefc v2, score 17.5, dist 22.5m, area 357m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 22.5m'], margin -15.2 over next candidate. identity_held: rejected 21/27m2 shed nearest candidates; chose 357m2 16x22m footprint 22.5m by size convergence. Awaiting judge.
Frame: u axis 89.6deg from east, model 22.1x16.1m centred (-0.0,-0.0) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002248"; NAME='Oklahoma County Home for Girls'; GERS="10925f2a-02c6-41d4-b696-bc3f9652fefc"
ANG=89.62; EAVE=7.6; TOTAL=9.8; W=22.10; D=16.14; CU=-0.00; CV=-0.00
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.86, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.52930382,35.53584430)
FOOTPRINTS=[{'gersId': '10925f2a-02c6-41d4-b696-bc3f9652fefc', 'version': 2, 'outline': [[-97.5292155, 35.5357439], [-97.529214, 35.5359438], [-97.5293921, 35.5359447], [-97.5293937, 35.5357448], [-97.5292155, 35.5357439]]}]
OUTLINE_UV=[[-11.05, -8.07], [11.05, -8.06], [11.05, 8.07], [-11.05, 8.07]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005342b0aade6158c008c4904193c4414076a565a4de6158c03abf72ce99c44140b010678fe16158c0767bffd599c44140570d1d96e16158c044801d4993c441405342b0aade6158c008c4904193c44140",-97.52930382,35.53584430)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.5,over=0.45)
    # STAGE2
    for lv in (1.3,4.6): bays(s,F,6,1.1,lv,lv+1.9); bays(s,Bk,6,1.1,lv,lv+1.9); bays(s,Lf,4,1.1,lv,lv+1.9); bays(s,Rt,4,1.1,lv,lv+1.9)
    s.win(F,0.5,1.5,0.3,3.0,'door')
    # STAGE3
    s.box(CU-6,CU+6,V1,V1+2.4,3.35,3.65,mat='roof')
    for u in (CU-5.5,CU-2,CU+2,CU+5.5): s.column(u,V1+2.2,0.3,3.35,0.13)
    s.rail(((CU-6,V1+2.3),(CU+6,V1+2.3)),0.6,1.5,n=14); s.steps(F,0.5,w=2.6,top=0.6,n=3)
    s.chimney(CU+4,CV,8.8,10.6,0.8)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
