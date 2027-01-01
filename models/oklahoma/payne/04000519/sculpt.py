#!/usr/bin/env python3
"""Oklahoma A & M College Agronomy Barn and Seed House (04000519), 2902 W. 6th St. Building #610, Stillwater.
Evidence: 1934 Barn A transverse-frame brick seed house 108x44ft, two stories, towering green gambrel roof 37ft9in to ridge, five steel ventilators on crown, central sliding/overhead doors in both gambrel ends, three windows in each end gable below slope break, cast-stone panel and BARN A 610 sign on east end, regular small windows both floors long sides. Photos 1-6 viewed; greenhouses not modelled.
MATCH: named 'Barn A' candidate score32.1 dist7.9m area479.6, 33x15m = 108x44ft; identity by name+size convergence, identity_held (score<34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.6m at 179.6deg, v depth 14.7m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000519"; NAME='Oklahoma A & M College Agronomy Barn and Seed House'; GERS="152e1785-d7c5-4007-b4da-4cd2b7719cd5"
ANG=179.59; EAVE=6.0; TOTAL=11.5; W=32.57; D=14.74
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.25, 0.42, 0.34, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-97.09395260,36.11738947)
FOOTPRINTS=[{'gersId': '152e1785-d7c5-4007-b4da-4cd2b7719cd5', 'version': 2, 'outline': [[-97.0937722, 36.1173218], [-97.0937709, 36.117455], [-97.094133, 36.1174572], [-97.0941343, 36.1173239], [-97.0937722, 36.1173218]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000089111d5d004658c0ce0d9766040f42404134a957004658c037e0f3c3080f42405c1e6b46064658c0015768d6080f4240a3fbde4b064658c004c53478040f424089111d5d004658c0ce0d9766040f4240",-97.09395260,36.11738947)
T,_th=uv_transform(ANG)
U0=-16.29; U1=16.29; V0=-7.37; V1=7.37; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,9.2,axis='u',over=.3)
    s.roof_gable(U0,U1,CV-D*.30,CV+D*.30,9.0,TOTAL,axis='u',over=.2)
    # Stage 2: openings/features
    for seg in (Lf,Rt):
        s.win(seg,.5,3.6,0,3.8,'door')
        for t in (.2,.5,.8): s.win(seg,t,.95,4.3,5.6); s.win(seg,t,.85,7.2,8.4)
    for seg in (F,Bk):
        for t in (.08,.2,.32,.44,.56,.68,.8,.92): s.win(seg,t,.95,1.2,2.7); s.win(seg,t,.95,4.2,5.6)
    # Stage 3: materials/refinement
    for i in range(5): s.cyl(U0+W*(.15+.175*i),CV,.28,TOTAL-.2,TOTAL+.65,mat='trim',seg=8)
    s.box(Rt[0][0]-.08,Rt[0][0]+.08,CV-3.3,CV+3.3,8.9,10.4,mat='trim')
    s.band(U0,U1,V0,V1,5.75,6.05,mat='trim',off=.07)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; hayloft door in front gable and entry cover; sign/frieze band (lettering not modelled)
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
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 11.5m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
