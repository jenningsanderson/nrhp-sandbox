#!/usr/bin/env python3
"""Citizens State Bank (80003279), 102 S. Broadway, Edmond.
Evidence: Citizens State Bank, Edmond: red sandstone two-story territorial commercial 25x80ft, beveled corner, arched openings, contrasting sandstone lintels, repetitive arched facade. 102 S Broadway.
MATCH: chosen GERS 2bb70fa7-0365-4a24-9b93-23117f2a1273 v2, score 90.0, dist 0.0m, area 2455m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 85.7 over next candidate. identity_held: point-in-footprint but footprint merged downtown block 2455m2; modelled 25x80ft bank at NRHP point. Awaiting judge.
Frame: u axis 83.3deg from east, model 7.6x24.4m centred (10.3,20.9) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003279"; NAME='Citizens State Bank'; GERS="2bb70fa7-0365-4a24-9b93-23117f2a1273"
ANG=83.25; EAVE=8.2; TOTAL=9.0; W=7.60; D=24.40; CU=10.27; CV=20.91
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.62, 0.4, 0.32, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.82, 0.74, 0.62, 1]; TEXTURE="stone"
ANCHOR=(-97.48096800,35.65388211)
FOOTPRINTS=[{'gersId': '2bb70fa7-0365-4a24-9b93-23117f2a1273', 'version': 2, 'outline': [[-97.4807663, 35.654064], [-97.4812269, 35.65411], [-97.4812517, 35.6540971], [-97.4813301, 35.6535549], [-97.4808553, 35.6535096], [-97.4808208, 35.653748], [-97.4809665, 35.6537619], [-97.4809572, 35.6538259], [-97.4808818, 35.6538187], [-97.4808571, 35.6539882], [-97.4809468, 35.6539968], [-97.4809457, 35.6540045], [-97.4807778, 35.6539878], [-97.4807663, 35.654064]]}]
OUTLINE_UV=[[22.11, -15.76], [22.27, 26.22], [20.59, 28.28], [-39.77, 28.28], [-39.69, -14.96], [-13.16, -14.96], [-13.18, -1.7], [-6.06, -1.7], [-6.04, -8.57], [12.82, -8.58], [12.82, -0.41], [13.67, -0.41], [13.62, -15.71]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000036e103e0c45e58c0d7be805eb8d34140265de96bcc5e58c048fe60e0b9d341403e29eed3cc5e58c048742a74b9d341402585c31cce5e58c0fed1dcafa7d34140eee64e55c65e58c09fcfdb33a6d3414024cf9ac4c55e58c0a7e9b303aed341402efeb627c85e58c077ef4d78aed34140a631b500c85e58c08ee32c91b0d34140770f75c4c65e58c0b201c754b0d3414029a3db5cc65e58c0267ca5e2b5d341406a4716d5c75e58c026d8c92ab6d34140b82979d0c75e58c0ea77616bb6d3414024e93f10c55e58c0d37d4adfb5d3414036e103e0c45e58c0d7be805eb8d34140",-97.48096800,35.65388211)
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
    bays(s,Bk,2,1.7,0.9,4.0,'arch'); bays(s,Bk,2,1.4,5.0,7.3,'arch')
    bays(s,Lf,7,1.6,0.9,4.0,'arch'); bays(s,Lf,7,1.3,5.0,7.3,'arch'); bays(s,Rt,7,1.3,1.4,3.6); bays(s,Rt,7,1.3,5.0,7.3)
    s.win(Bk,0.5,1.9,0.1,4.0,'arch')
    # STAGE3
    s.box(U1-1.3,U1,V0,V0+1.3,0,EAVE,mat='trim')  # beveled-corner emphasis block
    s.band(U0,U1,V0,V1,7.5,8.2,mat='trim',off=0.11); s.band(U0,U1,V0,V1,4.45,4.85,mat='trim',off=0.08)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
