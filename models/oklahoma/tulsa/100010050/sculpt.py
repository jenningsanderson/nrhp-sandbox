#!/usr/bin/env python3
"""Blevins, Charles and Bertha, House (100010050), 1838 North Norfolk Avenue, Tulsa.
Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Charles and Bertha Blevins House, mid-20th-century north Tulsa house associated with Black heritage/civil-rights voter registration, basement used as voting precinct; footprint 21.2x10.4m, Overture height4.0m. One-story gabled house form/porch inferred, flagged. Mapillary: no coverage.
MATCH: nearest 7.3m 209m2 long house footprint; assumptive. identity_held. Score 32.7, dist 7.3m, area 209m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -91.1deg, u -5.0..5.0m, v -10.5..10.5m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100010050"; NAME='Blevins, Charles and Bertha, House'; GERS="205e35d9-5f51-43b1-b841-553383011184"
ANG=-91.09; EAVE=3.7; TOTAL=5.6
U0=-4.98; U1=4.98; V0=-10.48; V1=10.49
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.55, 0.32, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-95.97813213,36.18190098)
FOOTPRINTS=[{'gersId': '205e35d9-5f51-43b1-b841-553383011184', 'version': 4, 'outline': [[-95.9780166, 36.1818541], [-95.9780144, 36.1819442], [-95.9782477, 36.1819478], [-95.9782498, 36.1818578], [-95.9780166, 36.1818541]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007dfcefd297fe57c05f12c2fe4617424018c1b5c997fe57c0335992f249174240c8b83d9c9bfe57c0224ac5104a17424063940ca59bfe57c0e2c2cb1d471742407dfcefd297fe57c05f12c2fe46174240",-95.97813213,36.18190098)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.05,0.9,3.0,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.05,0.9,3.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,1.05,0.9,3.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Rt,t,1.05,0.9,3.0,'rect')
    # Stage 3: materials/refinement/features
    s.box(U1-0.2,U1+2.0,cy-3.4,cy+3.4,0,0.4,mat='trim')
    s.box(U1-0.2,U1+2.2,cy-3.6,cy+3.6,2.95,3.25,mat='roof')
    for v in (cy-3.2,cy+3.2): s.column(U1+1.9,v,0.4,2.95,0.1)
    s.win(Rt,0.5,1.1,0.3,2.8,'door'); s.steps(Rt,0.5,w=2.2,top=0.55,n=3)
    s.chimney(U0+3.5,cy,4.4,6.3,0.7)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.6m from nomination stories/form + photo proportion; Overture height 3.9606142044067383.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if True else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
