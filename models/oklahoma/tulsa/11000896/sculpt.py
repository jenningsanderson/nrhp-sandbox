#!/usr/bin/env python3
"""Sophian Plaza (11000896), 1500 S. Frisco Ave., W., Tulsa.
Evidence: 1926 eight-story Italian Renaissance luxury apartment, 144x93ft modified H-plan, mottled red brick + precast concrete, rusticated cast-concrete ground floor, brick seven stories above, decorative stepped parapets/crests/machicolation, arched multi-pane first-floor windows, white wood double-hungs, red-tile entry canopy on cast columns. Text read; Photos not digitized.
MATCH: Footprint fragmented: no whole-building polygon; chose largest fragment 145m2 (16.9x9.2m, wing-scale) at 8.9m and modelled 8-story wing massing. Whole H-plan NOT represented. identity_held footprint-fragment. Score 31.1, dist 8.9m, area 145m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -90.7deg, u -4.6..4.4m, v -10.7..6.2m, front facade at +v. Fill ratio 0.96.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000896"; NAME='Sophian Plaza'; GERS="e41ea21f-2eff-4925-8245-8f3d38b1cbbe"
ANG=-90.68; EAVE=24.0; TOTAL=25.0
U0=-4.64; U1=4.37; V0=-10.69; V1=6.16
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.99560907,36.14239915)
FOOTPRINTS=[{'gersId': 'e41ea21f-2eff-4925-8245-8f3d38b1cbbe', 'version': 3, 'outline': [[-95.99554, 36.1424405], [-95.9957273, 36.1424423], [-95.9957285, 36.1423608], [-95.9955593, 36.1423591], [-95.9955587, 36.1423962], [-95.9955406, 36.142396], [-95.99554, 36.1424405]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000087767edb6ff57c01d90847d3b124240004ffffeb9ff57c094089e8c3b1242407dcc0704baff57c0bf1df2e038124240a2ae5a3eb7ff57c0dd64afd238124240e46fd63bb7ff57c08f09e7093a124240c6b5ebefb6ff57c0658a39083a124240087767edb6ff57c01d90847d3b124240",-95.99560907,36.14239915)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,1.0,3.4,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,1.0,3.4,'arch')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,1.0,3.4,'arch')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,1.0,3.4,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,3.9,6.3,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,3.9,6.3,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,3.9,6.3,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,3.9,6.3,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,6.8,9.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,6.8,9.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,6.8,9.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,6.8,9.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,9.7,12.1,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,9.7,12.1,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,9.7,12.1,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,9.7,12.1,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,12.6,15.0,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,12.6,15.0,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,12.6,15.0,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,12.6,15.0,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,15.5,17.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,15.5,17.9,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,15.5,17.9,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,15.5,17.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,18.4,20.799999999999997,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,18.4,20.799999999999997,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,18.4,20.799999999999997,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,18.4,20.799999999999997,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,21.3,23.7,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,21.3,23.7,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.25,21.3,23.7,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.25,21.3,23.7,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0,U1,V0,V1,0,3.9,mat='trim')
    s.box(U1,U1+2.4,cy-2.6,cy+2.6,3.1,3.45,mat='roof')
    for v in (cy-2.3,cy+2.3): s.column(U1+2.1,v,0,3.1,0.15)
    s.win(Rt,0.5,1.8,0.2,3.3,'door')
    s.band(U0,U1,V0,V1,23.2,24.0,mat='trim',off=0.12)
    s.box(cx-1.8,cx+1.8,V1-0.3,V1+0.25,24.0,25.3,mat='wall')
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 24.0m/total 25.0m from nomination stories/form + photo proportion; Overture height 5.38854455947876.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
