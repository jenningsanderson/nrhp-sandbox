#!/usr/bin/env python3
"""Brockway Community Center (100005862), 1440 North Everest Ave., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: two-story dwelling later Brockway Community Center, purchased in 1968 by the Oklahoma City Federation of Colored Women's Clubs. Roof, porch and materials are inferred from footprint/form. MATCH: score 90.0, margin 53.0 over next coordinator candidate, dist 0.0 m, area 215.0 m2; GERS 1b3e2a4e-0c79-4171-80fc-ca8b781aa691 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=20.4 m D=12.3 m at 88.6 deg, footprint fill 0.66. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100005862'; NAME='Brockway Community Center'; GERS='1b3e2a4e-0c79-4171-80fc-ca8b781aa691'
ANG=88.594; EAVE=7.5; TOTAL=9.5; W=20.365; D=12.314; CU=0.323; CV=-1.810; PX=0.959; PY=-6.283; BAYS=5; FLOORS=2
WALL=[0.72, 0.66, 0.55, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE='clapboard'
ANCHOR=(-97.49110955,35.48356772)
FOOTPRINTS=[{'gersId':'1b3e2a4e-0c79-4171-80fc-ca8b781aa691','version':2,'outline':[[-97.4910883, 35.483615], [-97.4910868, 35.4836754], [-97.4911556, 35.4836768], [-97.4911573, 35.4836199], [-97.4911656, 35.4836201], [-97.491166, 35.4836065], [-97.4911609, 35.4836063], [-97.4911614, 35.4835876], [-97.4911567, 35.4835875], [-97.4911592, 35.4835057], [-97.4911567, 35.4835056], [-97.4911579, 35.4834665], [-97.4910888, 35.483465], [-97.4910877, 35.4835011], [-97.4910524, 35.4835004], [-97.4910522, 35.4835046], [-97.4910139, 35.4835038], [-97.4910114, 35.4835873], [-97.4910668, 35.4835885], [-97.4910665, 35.483599], [-97.4910885, 35.4835995], [-97.4910883, 35.483615]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000016000000b0fc9efd6d5f58c0726da818e7bd4140d45f54f76d5f58c09b705413e9bd4140d3cfe5176f5f58c0beea121fe9bd4140442c071f6f5f58c0ef18c341e7bd4140e53ad7416f5f58c019987043e7bd41400fba84436f5f58c007d15ad1e6bd4140bba4202e6f5f58c0dd51adcfe6bd4140af8339306f5f58c02560cf32e6bd414086ed821c6f5f58c090a0f831e6bd41404a48ff266f5f58c0fd76c883e3bd414086ed821c6f5f58c068b7f182e3bd4140036b8b216f5f58c0151bf33ae2bd4140a4dbb7ff6d5f58c05de15d2ee2bd4140f1bd1afb6d5f58c03e0a325de3bd4140d4a70b676d5f58c02ccd5257e3bd41403fe834666d5f58c0983b8e7ae3bd4140699890c56c5f58c0f13ed873e3bd4140a53d14bb6c5f58c067214b30e6bd4140b08971a36d5f58c0611c5c3ae6bd4140516a2fa26d5f58c06cb07092e6bd414045bc75fe6d5f58c0546ea296e6bd4140b0fc9efd6d5f58c0726da818e7bd4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,h0,h1,w=1.0,kind='rect'):
        for i in range(n):s.win(seg,(i+.5)/n,w,h0,h1,kind)
    def grid(seg,n,fl,top):
        rows=max(1,min(fl,16));fh=top/max(fl,1)
        for j in range(rows):
            h0=.65+j*fh*(fl/rows);h1=min(top-.45,h0+max(1.15,fh*.58))
            for i in range(n):
                if seg is F and j==0 and i==n//2:continue
                s.win(seg,(i+.5)/n,1.05,h0,h1)
    def door(seg):s.win(seg,.5,1.55,.2,3.15,'door')
    # Stage 1: footprint-rooted massing/roof
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_hip(X0,X1,Y0,Y1,EAVE,TOTAL,min(W,D)*.32,over=.35);s.box(X0+W*.12,X1-W*.12,Y1,Y1+2.2,3.25,3.55,mat='roof')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    [s.column(X0+W*.14+i*W*.18,Y1+2.05,0,3.25,.13) for i in range(5)];s.chimney(CU+W*.24,CV,EAVE,TOTAL+.5,.72,mat='accent');s.steps(F,.5,w=2.5,top=.5,n=3)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5 m/total 9.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
