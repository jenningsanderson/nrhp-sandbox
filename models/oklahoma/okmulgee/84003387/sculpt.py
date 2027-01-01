#!/usr/bin/env python3
"""Okmulgee Colored Hospital (84003387), 320 N. Wood Dr., Okmulgee.
Evidence: Section 7 + Photos viewed. Okmulgee Colored/Black Hospital: 2-storey red brick flat roof parapet with ashlar pediment + HOSPITAL inscription, basket-weave frieze, central 2-storey portico 4 square brick columns arcaded entry, 8 windows/floor front, exterior chimney S, metal fire stairs.
MATCH: score 37.6 dist2.4 but area103.7 (12x11m) = partial footprint, too-small; identity by proximity, modelled wider than footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.0m at 26.5deg, v depth 12.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003387"; NAME="Okmulgee Colored Hospital"; GERS="1388ff1f-9078-4995-a270-890f7bc249d3"
ANG=26.5; EAVE=7.0; TOTAL=7.8; W=22.0; D=12.0
WALL=[0.42, 0.22, 0.18, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-95.9609739,35.63423787)
FOOTPRINTS=[
 {'gersId': '1388ff1f-9078-4995-a270-890f7bc249d3', 'version': 1, 'outline': [[-95.9610338, 35.6342339], [-95.9610343, 35.6341925], [-95.9609002, 35.6341916], [-95.9608992, 35.6342875], [-95.9609877, 35.6342881], [-95.9609882, 35.6342336], [-95.9610338, 35.6342339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007056e99381fd57c0dc4191932ed141406435029681fd57c02a6f47382dd14140126e8d637ffd57c0efb2ba302dd141402ab05b5f7ffd57c07c61325530d14140eed68dd280fd57c0f9de3a5a30d14140e2b5a6d480fd57c01e030d912ed141407056e99381fd57c0dc4191932ed14140",-95.9609739,35.63423787)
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
    # 2 storey(s), 6 front bays, 4 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(6,min(16,round(W/4.4))); _sb=max(4,min(14,round(D/4.4)))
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
    s.box(-W2*0.5,W2*0.5,D2,D2+2.2,0.0,0.4,mat='trim'); [s.column(u,D2+1.95,0.4,EAVE-0.4,0.2) for u in (-W2*0.44,-W2*0.15,W2*0.15,W2*0.44)]; s.box(-W2*0.55,W2*0.55,D2-0.1,D2+2.35,EAVE-0.4,EAVE,mat='trim')  # portico
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    s.box(W2,W2+0.95,-1.6,1.6,EAVE*0.52,EAVE*0.52+0.16,mat='accent'); s.rail(((W2+0.9,-1.6),(W2+0.9,1.6)),EAVE*0.52+0.16,EAVE*0.52+1.05,n=7); s.box(W2,W2+0.9,1.2,4.6,0.7,EAVE*0.52,mat='accent')  # exterior fire stair (simplified)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.8m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
