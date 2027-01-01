#!/usr/bin/env python3
"""Okmulgee Armory (98001589), Jct. of 2nd. and Alabama Sts., Okmulgee.
Evidence: Section 7 + Photo viewed. 1937 WPA Okmulgee Armory: 1-storey limestone 210x147ft, central barrel-roof drill hall 85x125ft, flat-roof wings, square-topped towers/piers, tall vertical metal windows, stepped parapet entry, flagpole, chimney.
MATCH: score 90 point-in area1940.9 vs documented 2870m2, footprint partial/too-small. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 54.7m at 89.4deg, v depth 35.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="98001589"; NAME="Okmulgee Armory"; GERS="51389ab6-58a4-4a83-8746-6aaa6e5cc16a"
ANG=89.4; EAVE=6.5; TOTAL=9.0; W=54.7; D=35.5
WALL=[0.62, 0.57, 0.49, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-95.97679728,35.62716315)
FOOTPRINTS=[
 {'gersId': '51389ab6-58a4-4a83-8746-6aaa6e5cc16a', 'version': 4, 'outline': [[-95.9765754, 35.6272823], [-95.9766411, 35.6272826], [-95.97664, 35.6274308], [-95.9769607, 35.6274323], [-95.9769617, 35.6272797], [-95.9769966, 35.6272798], [-95.9769982, 35.6270452], [-95.9769619, 35.627045], [-95.9769629, 35.6269003], [-95.9766464, 35.6268989], [-95.9766454, 35.6270406], [-95.9765771, 35.6270403], [-95.9765754, 35.6272823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000000451b3680fe57c009ee51c94ad041407c1bac4981fe57c0c82cd6cb4ad04140cafd0e4581fe57c0664007a74fd041408cfe2b8686fe57c01f7a9cb34fd0414074bc5d8a86fe57c0ec7882b34ad041406853bf1c87fe57c0803859b44ad041400e50752387fe57c0908e610443d04140097c348b86fe57c0670fb40243d04140f139668f86fe57c0222ddf443ed0414065f0e65f81fe57c0feb220393ed041407c32b55b81fe57c0d221cbdd42d0414071a13c3d80fe57c013e346db42d0414000451b3680fe57c009ee51c94ad04140",-95.97679728,35.62716315)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 1 storey(s), 9 front bays, 6 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(9,min(16,round(W/4.4))); _sb=max(6,min(14,round(D/4.4)))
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
    [(s.box(u-1.55,u+1.55,D2-3.0,D2,0,EAVE+1.7,mat='wall'),s.pyramid(u,D2-1.5,1.9,1.85,EAVE+1.7,EAVE+3.4,mat='roof'),s.win(((u-1.55,D2),(u+1.55,D2)),0.5,0.85,EAVE-0.2,EAVE+1.15)) for u in (-W2+1.7,W2-1.7)]  # twin facade towers/piers
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.column(-W2+1.3,D2-1.3,EAVE-0.3,TOTAL+3.4,0.05,mat='trim')  # flagpole
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.0m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
