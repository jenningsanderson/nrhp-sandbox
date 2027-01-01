#!/usr/bin/env python3
"""Gillespie Drilling Company Building (12001039), 317 W. Broadway, Cushing.
Evidence: Organic polygonal Gillespie Drilling Co. building, folded-plate metal roof wide overhangs, conical teepee-like structure/skylight rising through centre, clerestory windows mimicking roof shape, vertical wood board walls, NW entry with floor-to-ceiling sidelight, sliding glass door NE, matching folded-plate carport west to street, oil-pipe downspouts/ornament. Text read; Photos PDF not digitized, photos embedded in Text PDF - text-led.
MATCH: score37.3 dist2.7m area781.4 polygonal footprint, margin 16.7. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 40.3m at 50.4deg, v depth 38.7m, front facade at +v (bearing 315).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12001039"; NAME='Gillespie Drilling Company Building'; GERS="cd232e05-9173-42d9-859b-a5a9b5bc375c"
ANG=50.43; EAVE=3.4; TOTAL=6.2; W=40.34; D=38.68
WALL=[0.48, 0.34, 0.22, 1]; ROOF=[0.55, 0.58, 0.6, 1]; ACCENT=[0.22, 0.3, 0.36, 1]; TEXTURE="wood"
ANCHOR=(-96.77588483,35.98130080)
FOOTPRINTS=[{'gersId': 'cd232e05-9173-42d9-859b-a5a9b5bc375c', 'version': 4, 'outline': [[-96.7757206, 35.981236], [-96.7757197, 35.9814574], [-96.7760523, 35.9814582], [-96.7760533, 35.9812086], [-96.7758816, 35.9812082], [-96.7758815, 35.9812364], [-96.7757206, 35.981236]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000058f50368a53158c035d4282499fd41403a973d64a53158c066b56565a0fd4140141f44d7aa3158c00db21b6ca0fd4140fcdc75dbaa3158c0e8c64f3e98fd41405d644c0ba83158c094c8f43a98fd41409204e10aa83158c088d2832799fd414058f50368a53158c035d4282499fd4140",-96.77588483,35.98130080)
T,_th=uv_transform(ANG)
U0=-17.52; U1=22.82; V0=-15.97; V1=22.71; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    for i in range(6):
        a=U0+W*i/6; b=U0+W*(i+1)/6; hh=EAVE+.9 if i%2==0 else EAVE+.15
        s.box(a,b,V0-.5,V1+.5,hh,hh+.28,mat='roof')
    # Stage 2: openings/features
    s.win(F,.42,1.2,.1,2.8,'door'); s.win(F,.56,1.4,.1,3.1)
    for t in (.14,.26,.78,.9): s.win(F,t,.65,.6,3.0)
    for seg in (Lf,Rt,Bk):
        for t in (.3,.7): s.win(seg,t,2.4,2.0,3.25)
    # Stage 3: materials/refinement
    s.cone(CU,CV,3.4,4.1,TOTAL,mat='roof',seg=10)
    s.cyl(CU,CV,.35,TOTAL-.4,TOTAL+.7,mat='trim',seg=8)
    s.box(U0-W*.28,U0,V1-D*.25,V1+D*.05,2.9,3.35,mat='roof')
    for u,v in ((U0-W*.24,V1-D*.2),(U0-W*.24,V1),(U0-.4,V1)): s.column(u,v,0,2.95,.09,mat='trim')
    for t in (.2,.5,.8): s.column(U0+W*t,V1+.35,0,3.6,.07,mat='accent')
    # Stage 5 judge fix: ribbon/clerestory glazing band across front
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
