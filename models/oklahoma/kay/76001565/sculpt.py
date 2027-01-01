#!/usr/bin/env python3
"""Marland-Paris House (76001565), 1000 E. Grand, Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse; photo 2-story white stucco low hipped tile roof dormer/upper section full porch/loggia front symmetrical windows.
MATCH: identity_held: nearest score 20.2 dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled inside frame subset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.9deg from east; model rect u[-20.17,19.33] v[-9.78,10.68] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001565"; NAME='Marland-Paris House'; GERS="0bbca60b-a684-4ebd-b1fc-119081d1e5e5"
ANG=-1.93; EAVE=7.4; TOTAL=10.0
U0,U1,V0,V1=-20.17,19.33,-9.78,10.68
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.62, 0.38, 0.28, 1]; ACCENT=[0.7, 0.58, 0.44, 1]; TEXTURE="stucco"
ANCHOR=(-97.07141452,36.70279965)
FOOTPRINTS=[
 {'gersId': '0bbca60b-a684-4ebd-b1fc-119081d1e5e5', 'version': 2, 'outline': [[-97.0712004, 36.7027396], [-97.0711961, 36.7028411], [-97.0712548, 36.7028427], [-97.0712539, 36.7028643], [-97.0712714, 36.7028648], [-97.0712703, 36.7028924], [-97.0715457, 36.7028999], [-97.0715469, 36.7028714], [-97.0715657, 36.7028719], [-97.0715668, 36.7028461], [-97.0716385, 36.7028481], [-97.0716424, 36.7027562], [-97.0715718, 36.7027543], [-97.0715725, 36.7027374], [-97.0714827, 36.702735], [-97.0714836, 36.702713], [-97.0713522, 36.7027095], [-97.0713512, 36.7027333], [-97.0712619, 36.7027309], [-97.0712615, 36.7027412], [-97.0712004, 36.7027396]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000935d1f8c8e4458c054cd075ff35942409346167a8e4458c0706479b2f6594240b7eb4a708f4458c0bd5de5bff6594240998d846c8f4458c052031775f7594240f808ebb58f4458c03ac14879f759424045eb4db18f4458c0b14dcf60f8594240d86a6a34944458c04b6eb99ff859424055e87239944458c09925a6b0f7594240fb404d88944458c081e3d7b4f7594240ae5eea8c944458c082cf6adcf65942409ca8a5b9954458c022c731edf6594240724001ca954458c0d70748eaf35942403714e3a1944458c0cbcf57daf3594240c0b2d2a4944458c08956934cf3594240b5ae2c2c934458c095607138f3594240d20cf32f934458c0aebce47ff2594240da5fd108914458c0548b8862f2594240f1a19f04914458c0b3a72e2af3594240da7c128e8f4458c0bfb10c16f3594240b1fd648c8f4458c0a1c6736cf3594240935d1f8c8e4458c054cd075ff3594240",-97.07141452,36.70279965)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(-13,13,-7,7,0,EAVE); s.roof_hip(-13,13,-7,7,EAVE,TOTAL,5.0,over=0.6); s.walls(-5,5,-4,4,7.4,9.2)
    [s.win(F,t,1.4,h,h+2.1) for t in (0.2,0.35,0.5,0.65,0.8) for h in (1.2,4.8)]; [s.win(Bk,t,1.4,h,h+2.1) for t in (0.25,0.5,0.75) for h in (1.2,4.8)]; s.win(F,0.5,1.8,0.2,3.2,'arch')
    s.box(-13,13,7,9.6,3.7,4.1,mat='roof'); [s.column(u,9.2,0,3.7,0.14,mat='trim') for u in range(-12,13,6)]; s.rail(((-12,9.2),(12,9.2)),0.2,1.0,n=16); [s.chimney(u,0,8.8,11.0,0.9) for u in (-9,9)]
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
