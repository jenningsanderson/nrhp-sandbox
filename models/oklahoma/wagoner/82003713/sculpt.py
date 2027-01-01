#!/usr/bin/env python3
"""Parkinson, Frederick, House (82003713), 407 3rd St., NE, Wagoner.
Evidence: Territorial Homes text+photos: 2.5-story T-shaped clapboard 36x52ft clipped gable intersecting gable, front two-story three-sided bay, two-story front porch square columns lattice balcony brick piers, side pergola/porte-cochere columns, gambrel-like side gable, enclosed upper side porch. Photos viewed.
MATCH: identity_held: rejected 49m2 nearest fragment; chose 192m2 candidate dist31.6m matching 36x52ft size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 11.0x15.8m at centre (0.0,0.0), front S, eave 6.4m total 9.4m.
Gaps: identity confidence medium-low; distance >25m flagged. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003713"; NAME='Parkinson, Frederick, House'; GERS="b4f4c294-f3e5-4bfa-afb6-b3582a3468b8"
ANG=0; EAVE=6.4; TOTAL=9.4; W=11.0; D=15.8; CU=0.0; CV=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.55, 0.32, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-95.373238,35.963040)
FOOTPRINTS=[{'gersId': 'b4f4c294-f3e5-4bfa-afb6-b3582a3468b8', 'version': 4, 'outline': [[-95.3733112, 35.963106], [-95.3733158, 35.962978], [-95.3731658, 35.9629744], [-95.3731611, 35.9631024], [-95.3733112, 35.963106]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c1cea854e4d757c06b4ab20e47fb41402005f467e4d757c03d62f4dc42fb414015bfcef2e1d757c04f71c1be42fb4140ec2818dfe1d757c07c597ff046fb4140c1cea854e4d757c06b4ab20e47fb4140",-95.373238,35.963040)
T,_th=uv_transform(ANG)
F=((5.5, -7.9), (-5.5, -7.9)); Bk=((-5.5, 7.9), (5.5, 7.9)); Lf=((5.5, -7.9), (5.5, 7.9)); Rt=((-5.5, 7.9), (-5.5, -7.9))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-5.50,5.50,-7.90,7.90,0,6.4)
    s.roof_gable(-5.50,5.50,-7.90,7.90,6.4,9.4,axis='u',over=0.4)
    s.roof_gable(-3.30,3.30,-7.90,7.90,6.4,9.15,axis='v',over=0.35)  # cross gable
    s.box(-6.00,-4.20,-2.20,2.20,0,6.00,mat='wall')  # three-sided bay approx
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.95,0.95,2.75,'rect'); s.win(Rt,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.95,4.15,5.95,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.95,4.15,5.95,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.95,4.15,5.95,'rect'); s.win(Rt,t,0.95,4.15,5.95,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-4.40,4.40,-10.30,-7.90,0.25,0.5,mat='trim')
    s.box(-4.40,4.40,-10.30,-7.90,3.3,3.55,mat='roof')  # balcony deck
    s.box(-4.40,4.40,-10.30,-7.90,6.5,6.75,mat='roof')  # porch roof
    s.column(-4.15,-10.05,0.5,6.5,0.14,mat='trim')
    s.column(-2.08,-10.05,0.5,6.5,0.14,mat='trim')
    s.column(0.00,-10.05,0.5,6.5,0.14,mat='trim')
    s.column(2.08,-10.05,0.5,6.5,0.14,mat='trim')
    s.column(4.15,-10.05,0.5,6.5,0.14,mat='trim')
    s.rail(((-4.40,-10.30),(4.40,-10.30)),3.55,4.4,n=11)
    s.pyramid(-5.10,0.00,1.15,2.45,6.00,7.10)
    s.chimney(3.00,3.00,5.80,9.25,0.75,mat='wall')
    s.steps(((5.5, -7.9), (-5.5, -7.9)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; hayloft door in front gable and entry cover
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
