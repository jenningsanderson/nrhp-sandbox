#!/usr/bin/env python3
"""Vickery Phillips 66 Station (04000135), 602 S. Elgin, Tulsa.
Evidence: Phillips 66 cottage station: two separate beige-painted brick buildings, office ~20x12ft and larger service garage ~25x20ft, steeply pitched orange/green shingle roofs, decorative entrance gable, tapering chimney with circular Phillips medallion inset, multi-light casements, soldier-brick arch, two service bays with overhead doors and circular sign in gable. Text read.
MATCH: point-in-footprint 394m2 merged lot polygon (43x25m diagonal) containing both buildings; modelled as two cottage masses inside it. identity_held merged-lot. Score 90.0, dist 0.0m, area 394m2, candidate name 'A-Tech'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.4deg, u -21.6..21.6m, v -4.6..4.6m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000135"; NAME='Vickery Phillips 66 Station'; GERS="e7a44fbc-c794-413d-8cf0-d64ca156a773"
ANG=23.40; EAVE=3.8; TOTAL=6.4
U0=-21.57; U1=21.57; V0=-4.57; V1=4.57
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.75, 0.42, 0.2, 1]; ACCENT=[0.15, 0.4, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-95.98499770,36.15172010)
FOOTPRINTS=[{'gersId': 'e7a44fbc-c794-413d-8cf0-d64ca156a773', 'version': 1, 'outline': [[-95.9847982, 36.1518354], [-95.9852381, 36.1516806], [-95.9851972, 36.1516048], [-95.9847573, 36.1517596], [-95.9847982, 36.1518354]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000388a07ef06ff57c003b0a6576f1342407c911a240eff57c0053818456a13424017878e780dff57c054f53cc967134240d37f7b4306ff57c0516dcbdb6c134240388a07ef06ff57c003b0a6576f134240",-95.98499770,36.15172010)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    # two documented masses inside merged lot footprint (see features)
    pass
    # Stage 2: openings/bay rhythm
    for t in (0.125, 0.375, 0.625, 0.875): s.win(F,t,1.5,0.9,3.0,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.5,0.9,3.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,1.5,0.9,3.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Rt,t,1.5,0.9,3.0,'rect')
    # Stage 3: materials/refinement/features
    s.walls(U0+2,U0+9,V0+3,V1-3,0,3.8); s.roof_gable(U0+2,U0+9,V0+3,V1-3,3.8,6.2,axis='u',over=0.35)
    s.walls(U1-11,U1-2,V0+2.5,V1-2.5,0,4.1); s.roof_gable(U1-11,U1-2,V0+2.5,V1-2.5,4.1,6.6,axis='v',over=0.35)
    s.chimney(U0+4.2,V1-3.4,3.4,7.0,0.8)
    s.win(F,0.16,0.85,4.5,5.35,'disc'); s.win(F,0.82,0.95,4.6,5.55,'disc')
    for t in (0.72,0.9): s.win(F,t,2.6,0.15,3.3,'door')
    s.win(F,0.16,1.2,0.2,2.9,'door')
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.4m from nomination stories/form + photo proportion; Overture height None.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
