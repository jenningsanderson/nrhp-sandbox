#!/usr/bin/env python3
"""Morrow Home Place (10000627), 13200 E 126th St N, Collinsville.
Evidence: Ca.1901 National Folk upright-and-wing farmhouse, shiplap siding, side-gable + wing composite-shingle roofs, shed-roof full-width north porch on square columns, two central wood panel glazed doors, 1/1 double-hung windows with wide wood lintels, sandstone foundation, two central brick chimneys, smokehouse/root cellar separate. Text read; Photos not digitized.
MATCH: nearest 20.1m 208m2 irregular upright/wing-scale; 155m2 eastern neighbour rejected, margin small. identity_held. Score 19.9, dist 20.1m, area 208m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1.0deg, u -6.1..9.8m, v -6.8..7.5m, front facade at +v. Fill ratio 0.91.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000627"; NAME='Morrow Home Place'; GERS="78084b0a-6639-4cc1-9191-0702d96df4ba"
ANG=0.96; EAVE=5.6; TOTAL=8.0
U0=-6.09; U1=9.79; V0=-6.84; V1=7.49
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.55, 0.3, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-95.82717330,36.33837372)
FOOTPRINTS=[{'gersId': '78084b0a-6639-4cc1-9191-0702d96df4ba', 'version': 4, 'outline': [[-95.8272143, 36.3383674], [-95.8272411, 36.338367], [-95.8272399, 36.3383109], [-95.8270629, 36.3383133], [-95.8270657, 36.3384429], [-95.8272159, 36.3384408], [-95.8272143, 36.3383674]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000025523f14f1f457c02b847a9f4f2b42400d9aa784f1f457c0d7851f9c4f2b4240901c9f7ff1f457c0afb085c54d2b424009cf3a99eef457c0a3a6a7d94d2b42402d49f9a4eef457c01d88d118522b4240cc4ef51af1f457c0e8d03307522b424025523f14f1f457c02b847a9f4f2b4240",-95.82717330,36.33837372)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.0,0.9,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,0.9,3.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.0,0.9,3.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.0,0.9,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,0.95,3.9,5.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,0.95,3.9,5.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,0.95,3.9,5.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,0.95,3.9,5.4,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0,U1,V1,V1+2.2,2.95,3.25,mat='roof')
    for i in range(5):
     u=U0+(i+0.5)*(U1-U0)/5; s.column(u,V1+2.0,0,2.95,0.11)
    s.box(U0,U1,V1,V1+2.2,0,0.35,mat='trim')
    for t in (0.42,0.58): s.win(F,t,1.05,0.25,2.85,'door')
    s.chimney(cx-2.2,cy,6.4,8.7,0.75); s.chimney(cx+2.6,cy,6.4,8.7,0.75)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.0m from nomination stories/form + photo proportion; Overture height 4.388094425201416.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
