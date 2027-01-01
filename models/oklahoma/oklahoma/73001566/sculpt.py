#!/usr/bin/env python3
"""Harn House (73001566), NE 17th St. and Stiles, Oklahoma City.
Evidence: 1905 Harn House, two-story frame farmhouse, subdued Victorian lap siding+shingles, minimum ornament on porch railings/upstairs balcony/cornices, six rooms first floor, finished attic. Photo viewed (rotated): gabled frame house, porch/balcony, chimneys.
MATCH: chosen GERS 742e2a79-5e42-4f08-a35b-976a43306ff9 v2, score 39.9, dist 0.1m, area 186m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.1m'], margin 23.5 over next candidate. awaiting judge
Frame: u axis 87.2deg from east, model 22.7x10.3m centred (-0.4,-0.3) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="73001566"; NAME='Harn House'; GERS="742e2a79-5e42-4f08-a35b-976a43306ff9"
ANG=87.19; EAVE=6.4; TOTAL=9.2; W=22.66; D=10.28; CU=-0.42; CV=-0.28
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.5, 0.42, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-97.50694735,35.48653696)
FOOTPRINTS=[{'gersId': '742e2a79-5e42-4f08-a35b-976a43306ff9', 'version': 2, 'outline': [[-97.5069894, 35.486537], [-97.507001, 35.4865375], [-97.5070067, 35.4864426], [-97.5069629, 35.4864409], [-97.5069635, 35.4864312], [-97.506894, 35.4864284], [-97.5068877, 35.4865335], [-97.5068988, 35.486534], [-97.5068971, 35.4865638], [-97.5069115, 35.4865644], [-97.5069073, 35.4866342], [-97.5069592, 35.4866363], [-97.5069697, 35.4866367], [-97.5069738, 35.4865667], [-97.5069876, 35.4865672], [-97.5069894, 35.486537]]}]
OUTLINE_UV=[[-0.18, 3.81], [-0.18, 4.86], [-10.68, 4.86], [-10.67, 0.89], [-11.75, 0.89], [-11.75, -5.42], [-0.12, -5.42], [-0.11, -4.41], [3.19, -4.4], [3.19, -3.1], [10.91, -3.1], [10.92, 1.61], [10.91, 2.56], [3.17, 2.56], [3.16, 3.81]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000cb1aab83726058c0a0a52bd846be4140848252b4726058c088635ddc46be414096d63acc726058c0cb3049c043be414043f28414726058c0e97706b243be414001310917726058c084e0a76043be4140792288f3706058c03dec2a4943be4140a88f1bd9706058c04774cfba46be41406d18aa07716058c02f3201bf46be4140fcbb8800716058c07035fcb847be4140d89dee3c716058c0edb204be47be4140a2e6502b716058c0bc0e8b074abe4140011a0005726058c0f2c528194abe414007640a31726058c045c4831c4abe414072bb3c42726058c04ce94fd147be4140905e1e7c726058c035a781d547be4140cb1aab83726058c0a0a52bd846be4140",-97.50694735,35.48653696)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    # STAGE2
    for lv in (1.2,4.2): bays(s,F,6,1.0,lv,lv+1.8); bays(s,Bk,6,1.0,lv,lv+1.8); bays(s,Lf,3,1.0,lv,lv+1.8); bays(s,Rt,3,1.0,lv,lv+1.8)
    s.win(F,0.42,1.2,0.2,2.9,'door')
    # STAGE3
    s.box(U0+2,U1-6,V1,V1+2.0,3.15,3.4,mat='roof')
    for u in (U0+2.6,CU-2,U1-6.6): s.column(u,V1+1.8,0,3.15,0.11)
    s.rail(((U0+2,V1+1.9),(U1-6,V1+1.9)),0.5,1.4,n=12)
    s.chimney(CU-6,CV,7.6,9.8,0.75); s.chimney(CU+6,CV,7.6,9.8,0.75); s.steps(F,0.42,w=2.2,top=0.5,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
