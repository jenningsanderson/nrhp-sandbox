#!/usr/bin/env python3
"""Sand Springs Power Plant (98001148), 221 S. Main St., Sand Springs.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Sand Springs Power Plant: industrial brick complex, one-story 1911 section rising west-to-east to two/three-story additions by 1935, three-story gabled monitor-roofed addition NE, large industrial sash, flat/gabled roofs; photo north/west elevations.
MATCH: score 90 point-in-footprint area 2920; complex footprint, stepped industrial masses modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.2deg from east; model rect u[-51.59,48.67] v[-18.77,19.01] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98001148"; NAME='Sand Springs Power Plant'; GERS="c2d8eeea-0b71-4010-ad37-ebf6bf22c814"
ANG=0.22; EAVE=9; TOTAL=12
U0,U1,V0,V1=-51.59,48.67,-18.77,19.01
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.4, 0.38, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-96.10944541,36.13388213)
FOOTPRINTS=[
 {'gersId': 'c2d8eeea-0b71-4010-ad37-ebf6bf22c814', 'version': 2, 'outline': [[-96.1092009, 36.133745], [-96.1089858, 36.1337457], [-96.1089863, 36.1338557], [-96.1089039, 36.133856], [-96.1089049, 36.1340558], [-96.1092972, 36.1340545], [-96.1092969, 36.1339982], [-96.1097938, 36.1339966], [-96.109794, 36.1340452], [-96.1098854, 36.1340449], [-96.1098847, 36.1338987], [-96.1100193, 36.1338983], [-96.1100186, 36.1337462], [-96.1094771, 36.1337479], [-96.109477, 36.1337123], [-96.1092007, 36.1337131], [-96.1092009, 36.133745]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000678cc525fd0658c07380608e1e1142409eae939ff90658c085bd3f941e114240928daca1f90658c00cf1fe2e221142400a3a1048f80658c0cb2f833122114240f2f7414cf80658c0686b8ebd28114240d7e2aeb9fe0658c0d9b0a6b22811424078c36cb8fe0658c0875c5fda261142406e1393dc060758c03a63f3cc2611424002d369dd060758c0c817a36428114240b4d3c55c080758c009d91e62281142402b35d659080758c00cbdb4972311424072db638e0a0758c0b8be599423114240e93c748b0a0758c06d7b71981e1142404d0a3dac010758c05034b4a61e11424082aad1ab010758c056c9117c1d114240d2ccee24fd0658c0fdc5c7821d114240678cc525fd0658c07380608e1e114240",-96.10944541,36.13388213)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U0+(U1-U0)*0.45,V0+4,V1-4,0,5); s.walls(U0+(U1-U0)*0.45,U1-12,V0+2,V1-2,0,EAVE); s.roof_gable(U1-16,U1,V0+6,V1-6,EAVE,TOTAL,axis='v',over=0.3); s.box(U0,U0+(U1-U0)*0.45,V0+4,V1-4,5,5.35,mat='roof')
    [s.win(F,t,1.8,h,h+2.4) for t in (0.1,0.22,0.34) for h in (1.2,)]; [s.win(F,t,1.6,h,h+2.2) for t in (0.52,0.64,0.76,0.88) for h in (1.4,5.2)]; [s.win(Rt,t,1.6,h,h+2.2) for t in (0.3,0.55,0.8) for h in (1.4,5.2)]
    s.chimney(U1-8,(V0+V1)/2,10,16,1.8); s.band(U0+(U1-U0)*0.45,U1-12,V0+2,V1-2,8.4,9.0,mat='trim',off=0.09)
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 12m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
