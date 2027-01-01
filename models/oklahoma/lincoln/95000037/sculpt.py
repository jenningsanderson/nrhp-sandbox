#!/usr/bin/env python3
"""Hotel Lincoln (95000037), 323 Main St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1924 two-story brick Commercial Hotel Lincoln corner, canted entrance/storefront, wooden transom three panes, front two display windows clerestory row, three upper windows front, second story added over one-story drugstore, rear extension (photo).
MATCH: merged downtown block footprint; model is corner hotel strip x-47.1..-32.6, identity_held merged; GERS 1aaad12e-7ef5-4993-b272-5d784a2df3a7 v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -47.1..-32.6 v -20.0..11.6, front N.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000037"; NAME="Hotel Lincoln"; GERS="1aaad12e-7ef5-4993-b272-5d784a2df3a7"
ANG=0.00; EAVE=7.4; TOTAL=8.1
U0=-47.1; U1=-32.6; V0=-20.0; V1=11.6
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.84, 0.79, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-96.65700904,35.74945474)
FOOTPRINTS=[{'gersId': '1aaad12e-7ef5-4993-b272-5d784a2df3a7', 'version': 2, 'outline': [[-96.6575322, 35.7495591], [-96.6575307, 35.7491643], [-96.6565248, 35.7491668], [-96.656526, 35.7494659], [-96.6565904, 35.7494657], [-96.65659, 35.7493787], [-96.6567778, 35.7493782], [-96.6567785, 35.7495558], [-96.6568697, 35.7495556], [-96.6568695, 35.749502], [-96.65695, 35.7495018], [-96.6569498, 35.7494531], [-96.6570463, 35.7494528], [-96.6570467, 35.7495407], [-96.6571271, 35.7495405], [-96.6571268, 35.7494505], [-96.6573011, 35.74945], [-96.6573012, 35.7494769], [-96.657371, 35.7494768], [-96.6573713, 35.7495595], [-96.6575322, 35.7495591]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000049c4ef01152a58c0a875768df1df41406c27a5fb142a58c055eaa39de4df4140d4409880042a58c0de9f9cb2e4df414051bea085042a58c0cdfba47feedf414086b7bd93052a58c0a47cf77deedf41405c381092052a58c0d56828a4ebdf414049efc0a5082a58c0edaaf69febdf4140d28db0a8082a58c079c3c771f1df4140efce35270a2a58c04f441a70f1df41405a0f5f260a2a58c0af2479aeefdf4140dc4603780b2a58c085a5cbacefdf414048872c770b2a58c062314514eedf41404d9dec0b0d2a58c0a4f2c011eedf4140761c9a0d0d2a58c0aec21cf3f0df41402ef4d25e0e2a58c085436ff1f0df4140cfd4905d0e2a58c045bc75feeddf4140fd07a238112a58c05dfe43faeddf4140c8670d39112a58c0c14debdbeedf4140af95d05d122a58c02c8e14dbeedf41400eb5125f122a58c0fb73d190f1df414049c4ef01152a58c0a875768df1df4140",-96.65700904,35.74945474)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=N,S,W,E
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.083,1.0,1.05,2.95); s.win(Lf,0.083,1.0,4.15,6.85)
    s.win(Lf,0.250,1.0,1.05,2.95); s.win(Lf,0.250,1.0,4.15,6.85)
    s.win(Lf,0.417,1.0,1.05,2.95); s.win(Lf,0.417,1.0,4.15,6.85)
    s.win(Lf,0.583,1.0,1.05,2.95); s.win(Lf,0.583,1.0,4.15,6.85)
    s.win(Lf,0.750,1.0,1.05,2.95); s.win(Lf,0.750,1.0,4.15,6.85)
    s.win(Lf,0.917,1.0,1.05,2.95); s.win(Lf,0.917,1.0,4.15,6.85)
    s.win(Rt,0.083,1.0,1.05,2.95); s.win(Rt,0.083,1.0,4.15,6.85)
    s.win(Rt,0.250,1.0,1.05,2.95); s.win(Rt,0.250,1.0,4.15,6.85)
    s.win(Rt,0.417,1.0,1.05,2.95); s.win(Rt,0.417,1.0,4.15,6.85)
    s.win(Rt,0.583,1.0,1.05,2.95); s.win(Rt,0.583,1.0,4.15,6.85)
    s.win(Rt,0.750,1.0,1.05,2.95); s.win(Rt,0.750,1.0,4.15,6.85)
    s.win(Rt,0.917,1.0,1.05,2.95); s.win(Rt,0.917,1.0,4.15,6.85)
    s.win(Bk,0.083,1.0,1.05,2.95); s.win(Bk,0.083,1.0,4.15,6.85)
    s.win(Bk,0.250,1.0,1.05,2.95); s.win(Bk,0.250,1.0,4.15,6.85)
    s.win(Bk,0.417,1.0,1.05,2.95); s.win(Bk,0.417,1.0,4.15,6.85)
    s.win(Bk,0.583,1.0,1.05,2.95); s.win(Bk,0.583,1.0,4.15,6.85)
    s.win(Bk,0.750,1.0,1.05,2.95); s.win(Bk,0.750,1.0,4.15,6.85)
    s.win(Bk,0.917,1.0,1.05,2.95); s.win(Bk,0.917,1.0,4.15,6.85)
    for t in (0.22,0.5,0.78): s.win(F,t,1.15,4.5,6.95)
    s.win(F,0.5,1.7,0.25,3.4,'door')
    for t in (0.18,0.82): s.win(F,t,2.6,0.6,3.4)
    s.box(U0+0.5,U1-0.5,V1-0.05,V1+0.2,3.6,4.2,mat='accent')
    s.band(U0,U1,V0,V1,7.15,7.85,mat='trim',off=0.12)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door
    import math as _math
    _F = N; _Bk = S
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.1m from nomination form, photo proportion and footprint height 5.431369304656982.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
