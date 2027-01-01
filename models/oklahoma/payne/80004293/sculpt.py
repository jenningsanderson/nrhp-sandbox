#!/usr/bin/env python3
"""Stillwater Santa Fe Depot (80004293), 400 E. 10th St., Stillwater.
Evidence: Stillwater Santa Fe Depot two adjoining structures: 1915 red-brick depot approx 100x20ft green glazed terra-cotta shingle gable roof extended eave, arched openings east end, plus earlier frame depot three-gable wood-shingle roof two brick chimneys, bay/doors/windows trackside east, brick sidewalk/benches. Text read, photos viewed.
MATCH: named 'Stillwater Santa Fe Depot' candidate 401.3m2 at 167.7m; nearer Housing Authority footprints rejected wrong building - identity_held name convergence, NRHP point offset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 40.6m at -59.8deg, v depth 10.4m, front facade at +v (bearing 90).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80004293"; NAME='Stillwater Santa Fe Depot'; GERS="b8e0f1ad-3b75-44c2-a379-eda249cc5bc6"
ANG=-59.85; EAVE=4.4; TOTAL=7.4; W=40.56; D=10.35
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.3, 0.45, 0.35, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-97.05373592,36.11144538)
FOOTPRINTS=[{'gersId': 'b8e0f1ad-3b75-44c2-a379-eda249cc5bc6', 'version': 1, 'outline': [[-97.0537993, 36.1116274], [-97.0538945, 36.1115743], [-97.0536746, 36.1112709], [-97.0535753, 36.1113089], [-97.0537993, 36.1116274]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000d839e72714358c0342b80ce490e4240cbbbea01734358c07cc91011480e42400ee896676f4358c08d3ff61f3e0e4240e65718c76d4358c07aa0ba5e3f0e42400d839e72714358c0342b80ce490e4240",-97.05373592,36.11144538)
T,_th=uv_transform(ANG)
U0=-20.26; U1=20.30; V0=-5.17; V1=5.18; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,CV-D*.16,CV+D*.16,0,EAVE)
    s.roof_gable(U0,U1,CV-D*.16,CV+D*.16,EAVE,TOTAL,axis='u',over=.7)
    s.walls(U0,U0+W*.34,CV+D*.16,V1,0,3.9)
    s.roof_gable(U0,U0+W*.34,CV+D*.16,V1,3.9,6.4,axis='v',over=.5)
    # Stage 2: openings/features
    for t in (.12,.3,.5,.7,.88): s.win(F,t,1.15,1.15,3.3,'arch')
    s.win(F,.4,1.5,.15,3.0,'door')
    for t in (.2,.45,.7): s.win(Bk,t,1.05,1.2,3.1)
    s.win(Rt,.5,2.2,1.0,3.4,'arch')
    s.win(Lf,.5,1.3,.15,2.9,'door')
    # Stage 3: materials/refinement
    s.box(U0-.4,U1+.4,V1-D*.02,V1+.9,3.55,3.85,mat='roof')
    for i in range(8): s.column(U0+W*(.06+.125*i),V1+.65,0,3.6,.08,mat='trim')
    s.chimney(U0+W*.15,CV+D*.3,5.6,7.6,.8); s.chimney(U0+W*.28,CV+D*.3,5.6,7.6,.8)
    s.band(U0,U1,CV-D*.16,CV+D*.16,4.05,4.4,mat='trim',off=.09)
    s.box(CU-1.4,CU+1.4,CV+D*.16,CV+D*.16+1.0,4.4,5.6,mat='wall')
    s.pyramid(CU,CV+D*.16+.5,1.7,.8,5.6,6.6,mat='roof')
    # Stage 5 judge fix: documented arched openings aligned on the front face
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
