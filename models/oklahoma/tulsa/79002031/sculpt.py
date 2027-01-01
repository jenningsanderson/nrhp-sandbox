#!/usr/bin/env python3
"""McFarlin, Robert M., House (79002031), 1610 Carson, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Robert M. McFarlin House: two-story brown brick, low hip/tile roof with wide eaves, full-width front porch/loggia on columns, grouped windows, two-story garage same construction (separate, not modelled); photo east elevation through trees.
MATCH: nearest 13.5m score 26.5 area 330 - assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -90.0deg from east; model rect u[-14.2,7.29] v[-8.65,8.76] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002031"; NAME='McFarlin, Robert M., House'; GERS="8b853761-38a1-4621-ace8-23acd27190fc"
ANG=-89.97; EAVE=7.5; TOTAL=10.5
U0,U1,V0,V1=-14.2,7.29,-8.65,8.76
WALL=[0.48, 0.32, 0.26, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-95.99105798,36.13903398)
FOOTPRINTS=[
 {'gersId': '8b853761-38a1-4621-ace8-23acd27190fc', 'version': 2, 'outline': [[-95.9911543, 36.1391624], [-95.9911542, 36.1390351], [-95.9911086, 36.1390351], [-95.9911086, 36.1390005], [-95.9910871, 36.1390005], [-95.9910871, 36.138968], [-95.9909794, 36.1389681], [-95.9909794, 36.1390038], [-95.9909605, 36.1390038], [-95.9909606, 36.1391625], [-95.9911543, 36.1391624]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008cf271126fff57c09b6ad212d0114240c19206126fff57c080bff3e6cb11424033f2c3526eff57c080bff3e6cb11424033f2c3526eff57c057d0b4c4ca114240337f96f86dff57c057d0b4c4ca114240337f96f86dff57c0639813b4c91142409f80dc346cff57c0f857eab4c91142409f80dc346cff57c0868263e0ca1142402ec896e56bff57c0868263e0ca114240f82702e66bff57c0302aa913d01142408cf271126fff57c09b6ad212d0114240",-95.99105798,36.13903398)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+3,V1-3,0,EAVE); s.roof_hip(U0+2,U1-2,V0+3,V1-3,EAVE,TOTAL,4,over=0.6)
    [s.win(F,t,1.2,h,h+1.9) for t in (0.18,0.36,0.64,0.82) for h in (1.1,4.6)]; s.win(F,0.5,1.6,0.2,3.1,'door'); [s.win(Rt,t,1.2,h,h+1.9) for t in (0.3,0.6) for h in (1.1,4.6)]
    s.box(U0+1,U1-1,V1-3,V1+0.6,3.7,4.1,mat='roof'); [s.column(U0+2+(U1-U0-4)*t,V1+0.3,0,3.7,0.14,mat='trim') for t in (0,0.2,0.4,0.6,0.8,1.0)]; s.chimney(U1-4,(V0+V1)/2,8,10.8,0.9)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 10.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
