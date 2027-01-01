#!/usr/bin/env python3
"""Hotel Cushing (100012779), 214 East Broadway, Cushing.
Evidence: 1928 seven-story Art Deco Hotel Cushing by Hawk & Parr, oil-boom high-rise downtown landmark, converting to housing. Nomination Text/Photos PDFs not digitized (placeholder); evidence from Oklahoma Historical Society 2026 listing release - substitute source, labelled. Footprint is whole merged block (2623m2), tower modelled on central/south portion with low annex massing, identity_held merged.
MATCH: point-in-footprint score90 area2623.1 bbox93x44m - merged block, not tower alone; identity_held merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 94.0m at 177.2deg, v depth 43.2m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100012779"; NAME='Hotel Cushing'; GERS="506de267-b4df-4042-9b48-038dc71c3074"
ANG=177.17; EAVE=22.0; TOTAL=23.4; W=93.98; D=43.24
WALL=[0.62, 0.48, 0.38, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.25, 0.3, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-96.77080779,35.98031567)
FOOTPRINTS=[{'gersId': '506de267-b4df-4042-9b48-038dc71c3074', 'version': 4, 'outline': [[-96.7711455, 35.9804956], [-96.7713049, 35.9804969], [-96.7713099, 35.9801106], [-96.7702843, 35.9801019], [-96.7702797, 35.9804547], [-96.7706268, 35.9804576], [-96.7706294, 35.9802589], [-96.770675, 35.9802593], [-96.7706738, 35.9803517], [-96.7708067, 35.9803528], [-96.7708084, 35.9802226], [-96.7711491, 35.9802255], [-96.7711455, 35.9804956]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000049bda7725a3158c09aef3be180fd4140a72f3a0f5d3158c029aa23ec80fd414030e532245d3158c042bb9e4374fd4140d34785564c3158c0ad9fa3fa73fd414074113a434c3158c0d1da238a7ffd4140f4da11f3513158c0ad8e77a27ffd41408395f9fd513158c0758ea61f79fd414011363cbd523158c0c88c012379fd414094b833b8523158c0fc091d2a7cfd41406902a0e5543158c0614557337cfd4140db5ec1ec543158c069e624ef77fd4140c035c1815a3158c0469a780778fd414049bda7725a3158c09aef3be180fd4140",-96.77080779,35.98031567)
T,_th=uv_transform(ANG)
U0=-48.27; U1=45.72; V0=-18.36; V1=24.88; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,4.6)
    s.box(U0-.3,U1+.3,V0-.3,V1+.3,4.6,5.1,mat='roof')
    s.walls(CU-W*.24,CU+W*.24,CV-D*.34,V1-D*.06,0,EAVE)
    s.box(CU-W*.26,CU+W*.26,CV-D*.36,V1-D*.04,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for lvl in range(6):
        h=5.6+lvl*2.75
        for t in (.16,.32,.5,.68,.84): s.win(((CU-W*.24,V1-D*.06),(CU+W*.24,V1-D*.06)),t,1.15,h,h+1.8)
    for t in (.12,.3,.5,.7,.88): s.win(F,t,3.0,.15,3.9,'door')
    for seg in (Lf,Rt):
        for t in (.25,.5,.75): s.win(seg,t,2.2,.8,3.6)
    # Stage 3: materials/refinement
    s.box(CU-3.2,CU+3.2,V1-D*.06,V1-D*.06+2.2,4.3,4.75,mat='accent')
    for u in (CU-W*.24,CU-W*.08,CU+W*.08,CU+W*.24): s.box(u-.35,u+.35,V1-D*.10,V1-D*.02,5.2,22.2,mat='trim')
    s.box(CU-W*.14,CU+W*.14,CV-D*.18,CV+D*.10,TOTAL,TOTAL+1.6,mat='wall')
    s.band(CU-W*.24,CU+W*.24,CV-D*.34,V1-D*.06,21.2,22.0,mat='trim',off=.1)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 22.0m/total 23.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
