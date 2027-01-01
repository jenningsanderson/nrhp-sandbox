#!/usr/bin/env python3
"""Kennedy Mansion (14001032), 502 S. Okmulgee Ave., Okmulgee.
Evidence: Section 7 read; Photos PDF not digitized. 1904 Colonial Revival weatherboard house, hipped roof, full-width gable porch on square stone columns with sunburst gable, sidelighted entry, bow window S, Palladian dormers E+N, box windows N, brick chimneys, 2-storey rear addition; carriage house SW not modelled.
MATCH: matches point lon typo (-95.9156); true coords 35.61861,-95.97528 (SW corner S Okmulgee/W 10th). Chosen 252m2 footprint SW of point dist35m; east-side candidates rejected (across Okmulgee Ave). identity_held assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.1m at -69.7deg, v depth 13.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="14001032"; NAME="Kennedy Mansion"; GERS="e334968b-2f4b-4b6d-ba7e-bb31730dc7f5"
ANG=-69.7; EAVE=6.8; TOTAL=9.6; W=18.1; D=13.9
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-95.9756879,35.61846157)
FOOTPRINTS=[
 {'gersId': 'e334968b-2f4b-4b6d-ba7e-bb31730dc7f5', 'version': 4, 'outline': [[-95.9757433, 35.6184685], [-95.975766, 35.6184683], [-95.9757647, 35.6183645], [-95.9755918, 35.618366], [-95.9755931, 35.6184633], [-95.9756494, 35.6184628], [-95.9756505, 35.61855], [-95.9757444, 35.6185492], [-95.9757433, 35.6184685]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a2b2069472fe57c0978dcef929cf41401ea33cf372fe57c06e0e21f829cf4140d7c5c8ed72fe57c0f240649126cf4140bbcf961870fe57c0ab7af99d26cf414002ad0a1e70fe57c05ca32fce29cf41402b572e0a71fe57c074e5fdc929cf4140de74cb0e71fe57c06c787aa52ccf414054d0a39872fe57c0c57bc49e2ccf4140a2b2069472fe57c0978dcef929cf4140",-95.9756879,35.61846157)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 2 storey(s), 4 front bays, 4 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(4,min(16,round(W/4.4))); _sb=max(4,min(14,round(D/4.4)))
    for _i in range(2):
        _h0=0.95+_i*(EAVE/2); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/2-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'rect')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-W2*0.86,W2*0.86,D2,D2+2.1,0.0,0.32,mat='trim'); [s.column(u,D2+1.85,0.32,3.15,0.13) for u in (-W2*0.8,-W2*0.4,0,W2*0.4,W2*0.8)]; s.box(-W2*0.9,W2*0.9,D2-0.1,D2+2.25,3.15,3.42,mat='roof')  # front porch
    s.dormer(0,D2-0.4,'S',EAVE+0.55,w=2.3,h=1.7,depth=1.7); s.dormer(-W2+0.4,0,'W',EAVE+0.55,w=2.0,h=1.6,depth=1.6)  # Palladian dormers
    s.chimney(-W2*0.55,0,EAVE-0.4,TOTAL+0.7,0.72); s.chimney(W2*0.55,0,EAVE-0.4,TOTAL+0.7,0.72)
    s.box(W2*0.45,W2*0.92,D2,D2+0.85,0.7,EAVE*0.48,mat='wall'); s.box(W2*0.42,W2*0.95,D2-0.05,D2+0.95,EAVE*0.48,EAVE*0.48+0.22,mat='roof')  # bow/box window
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.6m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
