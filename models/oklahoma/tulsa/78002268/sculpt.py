#!/usr/bin/env python3
"""Haskell State School of Agriculture (78002268), 808 E. College St., Broken Arrow.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Haskell State School of Agriculture / Fine Arts Building, Broken Arrow: three-story brick, photo front - symmetrical sash windows, central pedimented entrance portico with columns, white cornice/frieze, flat/low roof, side fire escapes (not modelled), basement level.
MATCH: nearest 25.8m score 14.2 area 307 - assumptive identity_held; industrial 19596m2 candidate rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.6deg from east; model rect u[-14.12,14.17] v[-5.55,5.46] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002268"; NAME='Haskell State School of Agriculture'; GERS="6053cd2d-8a99-4266-b7cc-4a08804908b8"
ANG=-89.63; EAVE=11; TOTAL=12
U0,U1,V0,V1=-14.12,14.17,-5.55,5.46
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.78086015,36.05342005)
FOOTPRINTS=[
 {'gersId': '6053cd2d-8a99-4266-b7cc-4a08804908b8', 'version': 4, 'outline': [[-95.7808005, 36.0535467], [-95.7809208, 36.0535475], [-95.7809208, 36.0532938], [-95.7807985, 36.0532922], [-95.7808005, 36.0535467]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d40ca9a2f8f157c084a7469eda06424009313c9bfaf157c02ba4fca4da06424009313c9bfaf157c02f0acc54d20642400491459af8f157c0e2106047d2064240d40ca9a2f8f157c084a7469eda064240",-95.78086015,36.05342005)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof')
    [s.win(F,t,1.1,h,h+2.0) for t in (0.1,0.24,0.38,0.62,0.76,0.9) for h in (1.2,4.8,8.2)]; s.win(F,0.5,1.8,0.2,3.4,'door'); s.win(F,0.5,1.4,8.2,10.2,'arch'); [s.win(Rt,t,1.1,h,h+2.0) for t in (0.25,0.5,0.75) for h in (1.2,4.8,8.2)]
    [s.column((U0+U1)/2+dx,V1+1.0,0,4.2,0.16,mat='trim') for dx in (-1.4,1.4)]; s.box((U0+U1)/2-2.2,(U0+U1)/2+2.2,V1,V1+1.4,4.2,4.7,mat='trim'); s.pyramid((U0+U1)/2,V1+0.4,2.4,1.0,4.7,5.6,mat='trim'); s.band(U0,U1,V0,V1,10.4,11.0,mat='trim',off=0.1); s.box((U0+U1)/2-3,(U0+U1)/2+3,V1-0.2,V1+0.3,11.0,12.2,mat='trim'); s.steps(F,0.5,w=3,top=0.8,n=4)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11m/total 12m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
