#!/usr/bin/env python3
"""Electric Transformer House (16000372), 2412 N. Olie Ave., Oklahoma City.
Evidence: 1911 Electric Transformer House, rectangular one-story medium-brown brick, flat roof/parapet, about 45x30ft, concrete floors/roof, Classical Revival, east side of Olie Ave. Nomination photo viewed: tall brick box, raised basement, small vents, red doors/ladder.
MATCH: chosen GERS 615e206d-be6b-444a-8584-9743b609e5d0 v2, score 90.0, dist 0.0m, area 130m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 68.1 over next candidate. awaiting judge
Frame: u axis -89.4deg from east, model 14.1x9.3m centred (0.0,-0.0) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000372"; NAME='Electric Transformer House'; GERS="615e206d-be6b-444a-8584-9743b609e5d0"
ANG=-89.45; EAVE=5.2; TOTAL=5.6; W=14.12; D=9.33; CU=0.02; CV=-0.02
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.45, 0.3, 0.24, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-97.52856623,35.49386105)
FOOTPRINTS=[{'gersId': '615e206d-be6b-444a-8584-9743b609e5d0', 'version': 2, 'outline': [[-97.5285157, 35.4939251], [-97.5286186, 35.4939239], [-97.5286164, 35.4937978], [-97.5285142, 35.4937974], [-97.5285157, 35.4939251]]}]
OUTLINE_UV=[[-7.04, 4.65], [-6.99, -4.68], [6.95, -4.61], [7.08, 4.65]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000bbb8333d36158c036960bf038bf4140abc31be3d46158c03c9bfae538bf41404688e1d9d46158c01beb2cc434bf41402f1e392dd36158c0c7ecd1c034bf41400bbb8333d36158c036960bf038bf4140",-97.52856623,35.49386105)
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
    bays(s,F,4,0.8,3.4,4.6); bays(s,Bk,4,0.8,3.4,4.6); bays(s,Lf,2,0.9,2.2,4.2); bays(s,Rt,2,0.9,2.2,4.2)
    s.win(F,0.5,1.1,0.4,2.8,'door'); s.win(Rt,0.5,1.1,0.4,2.8,'door')
    # STAGE3
    s.band(U0,U1,V0,V1,0,1.1,mat='trim',off=0.07); s.band(U0,U1,V0,V1,4.8,5.25,mat='trim',off=0.09)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
