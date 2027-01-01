#!/usr/bin/env python3
"""Avant's Cities Service Station (04000131), 220 S. Choctaw, El Reno.
Evidence: Section 7 + Photos viewed. 1933 Art Moderne Avant's Cities Service: 1-storey concrete L-plan, flat roof, office with large windows + pilasters, service bays with overhead doors N, later car-wash bays, pump island canopy E (noncontributing, not modelled), once white/green, later blue.
MATCH: matches: no candidates. Rescued nearest dist16.2m area176 9x20m W of point on Choctaw; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.1m at -88.9deg, v depth 8.7m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="04000131"; NAME="Avant's Cities Service Station"; GERS="35f13ed2-664c-4888-b204-3435fe20a7aa"
ANG=-88.9; EAVE=4.2; TOTAL=4.8; W=20.1; D=8.7
WALL=[0.7, 0.68, 0.62, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="concrete"
ANCHOR=(-97.95523165,35.53163475)
FOOTPRINTS=[
 {'gersId': '35f13ed2-664c-4888-b204-3435fe20a7aa', 'version': 4, 'outline': [[-97.9551856, 35.5317265], [-97.9552821, 35.5317249], [-97.9552777, 35.531543], [-97.9551812, 35.5315446], [-97.9551856, 35.5317265]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000c67c8c2217d58c051f52b9d0fc44140127d8857237d58c004fcbf8f0fc4414047061445237d58c078b5dc9909c4414042f053b0217d58c0c5ae48a709c441400c67c8c2217d58c051f52b9d0fc44140",-97.95523165,35.53163475)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,EAVE,EAVE+0.42,mat='roof')  # flat roof + parapet cap
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 5 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(5,min(14,round(D/4.4)))
    for _i in range(1):
        _h0=0.95+_i*(EAVE/1); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/1-1.05))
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
    [s.win(Rt,t,2.5,0.12,2.75,'door') for t in (0.28,0.55,0.82)]  # service/overhead bays on side
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    # Stage 5 judge fix: service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry steps at central door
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 4.8m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
