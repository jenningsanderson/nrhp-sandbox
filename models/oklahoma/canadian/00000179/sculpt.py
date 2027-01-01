#!/usr/bin/env python3
"""El Reno High School (00000179), 405 S. Choctaw, El Reno.
Evidence: Section 7 materials + Photos viewed. 1911-12/1926 Late Gothic Revival El Reno High School: 3-storey brick + stone trim, flat roof parapet, central projecting entry bay with twin pinnacled towers + arched entry + broad stairs, grouped tall windows with stone quoins/mullions, side stairs.
MATCH: matches: no candidates (fetch hole). Rescued: point-in-footprint area2257, margin large; identity confident, complex footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 55.4m at -0.2deg, v depth 40.7m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="00000179"; NAME="El Reno High School"; GERS="ed57561c-1d5f-4771-861b-c03f1bcacd4f"
ANG=-0.2; EAVE=11.5; TOTAL=13.5; W=55.4; D=40.7
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.95441625,35.52989797)
FOOTPRINTS=[
 {'gersId': 'ed57561c-1d5f-4771-861b-c03f1bcacd4f', 'version': 2, 'outline': [[-97.9547232, 35.5297149], [-97.9541114, 35.5297126], [-97.9541093, 35.5300811], [-97.9547211, 35.5300833], [-97.9547232, 35.5297149]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e12e562f1a7d58c01adaa5b2cdc3414069ef4229107d58c0bba35a9fcdc34140ce137420107d58c0255d8eb2d9c34140465387261a7d58c0f0d302c5d9c34140e12e562f1a7d58c01adaa5b2cdc34140",-97.95441625,35.52989797)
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
    # 3 storey(s), 9 front bays, 7 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(9,min(16,round(W/4.4))); _sb=max(7,min(14,round(D/4.4)))
    for _i in range(3):
        _h0=0.95+_i*(EAVE/3); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/3-1.05))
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
    s.win(F,0.5,2.0,0.12,3.35,'arch')  # arched entry
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.18,mat='trim',off=0.09)  # cornice/belt band
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 13.5m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
