#!/usr/bin/env python3
"""Central High School (76001570), 700 block of N. Robinson, Oklahoma City.
Evidence: 1910 Central High School, four-story light dressed stone late-Gothic, half-block facing Robinson 7th-8th, crenelated towers framing three street entrances, main entrance full four-cornered tower with cupolas at corners, arched cornice over five fourth-floor tower windows, horizontal lines/overhanging window cornices, statuary niches. Photo viewed.
MATCH: chosen GERS 1efc32e6-4bd0-4947-938f-8b88bd2e783b v2, score 90.0, dist 0.0m, area 5623m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge
Frame: u axis 88.0deg from east, model 90.0x71.8m centred (4.6,0.8) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001570"; NAME='Central High School'; GERS="1efc32e6-4bd0-4947-938f-8b88bd2e783b"
ANG=87.98; EAVE=17.5; TOTAL=23.0; W=90.03; D=71.82; CU=4.56; CV=0.84
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.45, 0.42, 0.4, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51672755,35.47554018)
FOOTPRINTS=[{'gersId': '1efc32e6-4bd0-4947-938f-8b88bd2e783b', 'version': 2, 'outline': [[-97.516848, 35.4759924], [-97.5171136, 35.4759968], [-97.5171485, 35.4751864], [-97.516925, 35.4751797], [-97.5168776, 35.4751785], [-97.5168751, 35.4752476], [-97.5163545, 35.4752366], [-97.5163442, 35.4755241], [-97.5163378, 35.4756028], [-97.5163277, 35.4758897], [-97.5168511, 35.4759074], [-97.516848, 35.4759924]]}]
OUTLINE_UV=[[49.57, 12.68], [49.21, 36.76], [-40.43, 36.76], [-40.45, 16.48], [-40.44, 12.18], [-32.79, 12.23], [-32.34, -34.98], [-0.55, -34.79], [8.16, -35.07], [39.89, -34.86], [40.17, 12.63]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000003140a209146158c08192a751edbc41404714a463186158c015809076edbc41403bab05f6186158c082c06fe8d2bc4140075f984c156158c08e9c3bb0d2bc41403d02c985146158c094a12aa6d2bc414078a74c7b146158c052c0d1e9d4bc41401ea9bef30b6158c05e6e8b8dd4bc4140ad1e8bc80b6158c0dcfa44f9ddbc4140122cb3ad0b6158c069f1738de0bc4140366156830b6158c06b0025f4e9bc4140b4d9a216146158c052769f88eabc41403140a209146158c08192a751edbc4140",-97.51672755,35.47554018)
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
    s.prism(OUTLINE_UV,0,EAVE,cap='roof')
    # STAGE2
    for lv in (2.0,6.0,10.0,14.0): bays(s,Bk,14,1.7,lv,lv+2.6); bays(s,F,14,1.7,lv,lv+2.6); bays(s,Lf,10,1.7,lv,lv+2.6); bays(s,Rt,10,1.7,lv,lv+2.6)
    bays(s,Bk,3,2.6,0.4,5.2,'gothic')
    # STAGE3
    s.walls(CU-5,CU+5,V0-1.2,V0+4,0,21.0); s.band(CU-5,CU+5,V0-1.2,V0+4,20.2,21.0,mat='trim',off=0.12)
    for dx in (-4.4,4.4):
     for dy in (-0.6,3.4): s.cyl(CU+dx,V0+dy,0.85,21.0,22.4,mat='wall',seg=8); s.cone(CU+dx,V0+dy,1.05,22.4,23.4,mat='roof',seg=8)
    bays(s,((CU-5,V0-1.2),(CU+5,V0-1.2)),5,1.1,16.8,19.8,'arch')
    for u in (U0+4,U1-4): s.walls(u-3,u+3,V0-0.8,V0+3.4,0,19.4); s.band(u-3,u+3,V0-0.8,V0+3.4,18.7,19.4,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,16.6,17.5,mat='trim',off=0.12); s.steps(Bk,0.5,w=6,top=0.8,n=3)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
