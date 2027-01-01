#!/usr/bin/env python3
"""66 Motel (96001487), 3660 Southwest Blvd., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. 66 Motel: one-story stucco main building with stepped parapet + projecting offset front entry, motel wings (2 buildings), flat roofs, regular room doors/windows facing court/road; photo looking SE. Lower story below grade at rear not modelled.
MATCH: nearest 14.4m score 25.6 area 1242 Overture name Data Management Record Storage = reuse of motel footprint - identity_held, footprint includes wings/court. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.2deg from east; model rect u[-31.94,19.04] v[-22.34,16.14] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001487"; NAME='66 Motel'; GERS="3fe7eb8d-1a75-4fc5-9b9e-24e25816aac7"
ANG=89.24; EAVE=4.2; TOTAL=5.6
U0,U1,V0,V1=-31.94,19.04,-22.34,16.14
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.55, 0.35, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-96.01324817,36.11046894)
FOOTPRINTS=[
 {'gersId': '3fe7eb8d-1a75-4fc5-9b9e-24e25816aac7', 'version': 2, 'outline': [[-96.013284, 36.1101804], [-96.013001, 36.1103917], [-96.0131888, 36.1105575], [-96.0132062, 36.1105586], [-96.0132022, 36.1106398], [-96.0134248, 36.1106431], [-96.0134302, 36.1103115], [-96.013284, 36.1101804]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000d86322a5d90058c081542f641a0e42402e742502d50058c0fb9fb250210e42401a2bd615d80058c0ec6987bf260e4240af46d15ed80058c051a5c1c8260e42400e4f0a4ed80058c06851e971290e4240243db1f3db0058c09703988d290e4240d771570adc0058c0b56feeaf1e0e4240d86322a5d90058c081542f641a0e4240",-96.01324817,36.11046894)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-4,V0+6,V1-6,0,EAVE); s.box(U0+4,U1-4,V0+6,V1-6,EAVE,EAVE+0.35,mat='roof'); s.walls(U0,U0+12,V0,V0+10,0,3.8); s.walls(U1-12,U1,V1-10,V1,0,3.8)
    [s.win(F,t,1.1,0.8,2.8) for t in (0.2,0.32,0.44,0.62,0.74,0.86)]; [s.win(F,t,1.0,0.2,2.8,'door') for t in (0.26,0.5,0.8)]; [s.win(Bk,t,1.1,0.8,2.8) for t in (0.25,0.45,0.65,0.85)]
    s.box((U0+U1)/2-3,(U0+U1)/2+3,V1-6,V1-3.5,0,4.8,mat='wall'); s.box((U0+U1)/2-3.4,(U0+U1)/2+3.4,V1-6,V1-3.2,4.8,5.5,mat='trim'); s.band(U0+4,U1-4,V0+6,V1-6,3.8,4.2,mat='accent',off=0.07)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.6m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
