#!/usr/bin/env python3
"""Jackson Conoco Service Station (04000132), 301 S. Choctaw, (121 W. Wade), El Reno.
Evidence: Section 7 + Photos viewed. 1934 Jackson Conoco: single-storey house-with-bays, T-plan bright white glazed brick, steep front-facing + side gables, chimney, large multi-pane windows, service bay wing with overhead door, canopy (later).
MATCH: matches: no candidates. Rescued: 551m2 canopy/merged footprint E rejected; chosen 103m2 10x11m cottage footprint dist26m S, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.9m at -87.7deg, v depth 9.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="04000132"; NAME="Jackson Conoco Service Station"; GERS="d7d0a93e-0bc8-41d1-b4a6-8cbe959f2473"
ANG=-87.7; EAVE=3.8; TOTAL=7.4; W=10.9; D=9.5
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-97.95463145,35.5310532)
FOOTPRINTS=[
 {'gersId': 'd7d0a93e-0bc8-41d1-b4a6-8cbe959f2473', 'version': 4, 'outline': [[-97.9545812, 35.5311036], [-97.9546857, 35.5311009], [-97.9546817, 35.5310028], [-97.9545772, 35.5310055], [-97.9545812, 35.5311036]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000018d8bedb177d58c0d964e833fbc341405edd0c92197d58c02630421dfbc34140bde54581197d58c0cf0a56e6f7c3414077e0f7ca177d58c0813ffcfcf7c3414018d8bedb177d58c0d964e833fbc34140",-97.95463145,35.5310532)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 3 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(3,min(14,round(D/4.4)))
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
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    [s.win(Rt,t,2.5,0.12,2.75,'door') for t in (0.28,0.55,0.82)]  # service/overhead bays on side
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band and awning brackets; service/garage bay door with header on front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.brackets(_F, min(2.95, EAVE - 0.5), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.4m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
