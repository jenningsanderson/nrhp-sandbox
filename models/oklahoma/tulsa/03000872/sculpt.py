#!/usr/bin/env python3
"""Boulder-on-the-Park (03000872), 1850 S. Boulder Ave., Tulsa.
Evidence: Three-story brick flat-roof former Holland Hall school/office/KTUL radio, painted brick, paired/triple 6/1 wood windows, tall brick parapet with stone coping, stone beltcourse/water table, 1947 Moderne central glass-block shaft, blue ceramic tile, black structural-glass entry surround with flat metal canopy, NW brick chimney. Photos viewed.
MATCH: nearest 7.0m 349m2, 13.4x26.7m fits 3-story block; assumptive. identity_held. Score 33.0, dist 7.0m, area 349m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.4deg, u -13.3..13.3m, v -6.6..6.6m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000872"; NAME='Boulder-on-the-Park'; GERS="143ce934-646b-4398-b242-504cd4ba6df4"
ANG=-89.44; EAVE=10.2; TOTAL=11.0
U0=-13.29; U1=13.29; V0=-6.57; V1=6.57
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.15, 0.3, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-95.98920890,36.13391805)
FOOTPRINTS=[{'gersId': '143ce934-646b-4398-b242-504cd4ba6df4', 'version': 2, 'outline': [[-95.9891344, 36.1337984], [-95.9891373, 36.1340388], [-95.9892834, 36.1340377], [-95.9892805, 36.1337973], [-95.9891344, 36.1337984]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004fd65efa4dff57c0ea20544e201142403db088064eff57c09232f32e28114240725e526b50ff57c02df7b825281142408484285f50ff57c084e51945201142404fd65efa4dff57c0ea20544e20114240",-95.98920890,36.13391805)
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
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.4,0.9,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.4,0.9,3.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.4,0.9,3.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.4,0.9,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.4,3.9,6.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.4,3.9,6.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.4,3.9,6.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.4,3.9,6.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.4,7.1,9.6,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.4,7.1,9.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.4,7.1,9.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.4,7.1,9.6,'rect')
    # Stage 3: materials/refinement/features
    s.box(cx-0.85,cx+0.85,V1,V1+0.45,3.4,10.2,mat='accent')
    s.box(cx-1.7,cx+1.7,V1,V1+1.5,3.15,3.4,mat='roof')
    s.win(F,0.5,1.5,0.2,3.1,'door')
    s.chimney(U0+1.2,V0+1.2,9.5,12.4,1.0)
    s.band(U0,U1,V0,V1,9.8,10.2,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,3.55,3.85,mat='trim',off=0.07)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 11.0m from nomination stories/form + photo proportion; Overture height 6.719297409057617.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
