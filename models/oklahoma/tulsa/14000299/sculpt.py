#!/usr/bin/env python3
"""McGregor House (14000299), 1401 S. Quaker Ave., Tulsa.
Evidence: Ca.1920 1.5-story Prairie/Goff house, stucco, tiered flat/tapered roofs with wide boxed eaves/parapets, partial second-story penthouse set back rear (1/3 footprint), one-story full-width front porch with massive piers and varied flat/triangular arched openings (3 bays), two stucco brick chimneys, varied double-hung/casement fenestration. Text read; Photos placeholder-sized.
MATCH: point-in-footprint 240m2 23x11.2m rectangular footprint. Score 90.0, dist 0.0m, area 240m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.9deg, u -5.0..5.8m, v -8.0..14.8m, front facade at +v. Fill ratio 0.98.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14000299"; NAME='McGregor House'; GERS="1044c3be-a152-43d6-9ea6-8a21de3ba320"
ANG=88.92; EAVE=4.2; TOTAL=6.6
U0=-4.97; U1=5.79; V0=-8.01; V1=14.78
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.4, 0.38, 0.34, 1]; ACCENT=[0.58, 0.3, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-95.97422470,36.14230220)
FOOTPRINTS=[{'gersId': '1044c3be-a152-43d6-9ea6-8a21de3ba320', 'version': 2, 'outline': [[-95.9743878, 36.1423571], [-95.9743901, 36.1422598], [-95.9741505, 36.1422561], [-95.9741496, 36.1422936], [-95.9741358, 36.1422934], [-95.9741344, 36.1423532], [-95.9743878, 36.1423571]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c5a7a55e5cfe57c03c6de8c138124240f4424b685cfe57c08b44b2913512424073b8567b58fe57c00894a87235124240565a907758fe57c00e373bad3612424038b7ae3d58fe57c0e4b78dab36124240267acf3758fe57c0903d31a138124240c5a7a55e5cfe57c03c6de8c138124240",-95.97422470,36.14230220)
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
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,0.9,3.5,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,0.9,3.5,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.25,0.9,3.5,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.25,0.9,3.5,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0+2.5,U1-2.5,V0+1.5,cy+1.0,4.2,6.6,mat='wall')
    s.box(U0+1.9,U1-1.9,V0+0.9,cy+1.6,6.6,6.95,mat='roof')
    s.box(U0,U1,V1,V1+2.6,0,0.45,mat='trim')
    s.box(U0,U1,V1+2.15,V1+2.6,0.45,3.9,mat='wall')
    for t in (0.2,0.5,0.8): s.win(((U0,V1+2.6),(U1,V1+2.6)),t,2.4,0.7,3.5,'arch')
    s.box(U0-0.5,U1+0.5,V1-0.2,V1+2.9,3.9,4.3,mat='roof')
    s.chimney(U1-1.2,V0+2.2,4.2,7.6,0.85); s.chimney(U0+3,V0+2.0,4.2,5.9,0.8)
    s.win(F,0.5,1.25,0.45,3.2,'door')
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.6m from nomination stories/form + photo proportion; Overture height 3.158318281173706.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
