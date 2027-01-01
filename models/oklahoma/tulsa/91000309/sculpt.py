#!/usr/bin/env python3
"""McLean, B. W., House and Office (91000309), 123 E. A St., Jenks.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. B.W. McLean House and Office, Jenks: two-story white clapboard Folk Victorian house, side-gable roof, full-width front porch on posts, central door, sash windows, brick chimneys; photo toward north. Office/other structures separate.
MATCH: nearest 21.6m score 18.4 area 90 north of point (photo toward N) - assumptive identity_held, footprint small vs house+porch; school centre candidate rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 87.2deg from east; model rect u[-5.24,5.26] v[-4.46,4.7] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="91000309"; NAME='McLean, B. W., House and Office'; GERS="73f16483-cbdf-4cd0-939d-5c1b5c5edae5"
ANG=87.24; EAVE=6.5; TOTAL=9.5
U0,U1,V0,V1=-5.24,5.26,-4.46,4.7
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.45, 0.35, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-95.96848770,36.02402375)
FOOTPRINTS=[
 {'gersId': '73f16483-cbdf-4cd0-939d-5c1b5c5edae5', 'version': 4, 'outline': [[-95.9685373, 36.0240693], [-95.9685373, 36.0239782], [-95.9684408, 36.0239782], [-95.9684354, 36.0240693], [-95.9685373, 36.0240693]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000311ddf83fcfd57c0372becb314034240311ddf83fcfd57c09268b8b7110342402c071feffafd57c09268b8b7110342407ad278d8fafd57c0372becb314034240311ddf83fcfd57c0372becb314034240",-95.96848770,36.02402375)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0+1.5,V1-1,0,EAVE); s.roof_gable(U0,U1,V0+1.5,V1-1,EAVE,TOTAL,axis='u',over=0.35)
    [s.win(F,t,1.0,h,h+1.8) for t in (0.18,0.82) for h in (1.0,4.2)]; s.win(F,0.5,1.3,0.2,2.9,'door'); s.win(F,0.5,1.0,4.2,6.0); [s.win(Rt,t,1.0,h,h+1.8) for t in (0.35,0.65) for h in (1.0,4.2)]
    s.box(U0-0.3,U1+0.3,V1-1,V1+1.3,3.3,3.6,mat='roof'); [s.column(U0+(U1-U0)*t,V1+1.1,0,3.3,0.09,mat='trim') for t in (0.03,0.28,0.5,0.72,0.97)]; s.chimney(U0+1.5,(V0+V1)/2,7,9.8,0.8); s.chimney(U1-1.5,(V0+V1)/2,7,9.8,0.8)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
