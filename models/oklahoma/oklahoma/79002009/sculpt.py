#!/usr/bin/env python3
"""Mid-Continent Life Building (79002009), 1400 Classen Dr., Oklahoma City.
Evidence: 1927 Mid-Continent Life Building, four-story classical white limestone, faces south, 150ft E-W x 70ft deep, formal balustraded entrance portico on four massive Corinthian columns spanning 2nd-3rd levels, three broad stone step flights, bronze doors, two penthouses.
MATCH: chosen GERS 546dcdcc-9896-4620-a625-2577cf618f0c v2, score 90.0, dist 0.0m, area 2004m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 73.9 over next candidate. awaiting judge; footprint depth double nomination (merged rear), modelled 24m-deep front block
Frame: u axis -0.7deg from east, model 45.9x24.0m centred (-0.0,0.0) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002009"; NAME='Mid-Continent Life Building'; GERS="546dcdcc-9896-4620-a625-2577cf618f0c"
ANG=-0.73; EAVE=16.5; TOTAL=19.0; W=45.87; D=24.00; CU=-0.00; CV=0.00
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.84, 0.81, 0.74, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.7, 0.64, 0.54, 1]; TEXTURE="ashlar"
ANCHOR=(-97.52597375,35.48334847)
FOOTPRINTS=[{'gersId': '546dcdcc-9896-4620-a625-2577cf618f0c', 'version': 2, 'outline': [[-97.5262236, 35.4835487], [-97.5262298, 35.4831535], [-97.5257239, 35.4831482], [-97.5257177, 35.4835435], [-97.5262236, 35.4835487]]}]
OUTLINE_UV=[[-22.93, 21.84], [-22.93, -21.85], [22.93, -21.85], [22.93, 21.85]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008918c0a5ad6158c0fc427eece4bd41408f4bc1bfad6158c056b950f9d7bd4140704edb75a56158c0860fdbccd7bd41406a1bda5ba56158c0c158dfc0e4bd41408918c0a5ad6158c0fc427eece4bd4140",-97.52597375,35.48334847)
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
    for lv in (5.2,9.0,12.8): bays(s,Bk,13,1.6,lv,lv+2.4); bays(s,F,13,1.6,lv,lv+2.4); bays(s,Lf,6,1.6,lv,lv+2.4); bays(s,Rt,6,1.6,lv,lv+2.4)
    bays(s,Bk,11,1.8,1.0,3.8); s.win(Bk,0.5,2.8,3.9,7.4,'door')
    # STAGE3
    s.box(CU-8,CU+8,V0-3.8,V0,8.6,9.3,mat='trim')
    for u in (CU-7,CU-2.4,CU+2.4,CU+7): s.column(u,V0-3.4,3.9,8.6,0.42)
    s.rail(((CU-8,V0-3.75),(CU+8,V0-3.75)),9.3,10.25,n=16)
    s.band(U0,U1,V0,V1,15.5,16.5,mat='trim',off=0.13); s.steps(Bk,0.5,w=10,top=3.9,n=10)
    s.box(CU-14,CU-5,CV-5,CV+5,EAVE,18.6,mat='wall'); s.box(CU+5,CU+14,CV-5,CV+5,EAVE,18.6,mat='wall')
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
