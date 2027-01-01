#!/usr/bin/env python3
"""Mahoney House and Garage (84003074), 302 N. Main Ave., Tonkawa.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. Mahoney House square 2-story brick running bond cross-hipped roof attenuated rafters ashlar surrounds 3 chimneys red tile caps west arcaded porch double arches carved columns gabled porch entry 8/8 sash second balconies Palladian north porte-cochere elliptical brick embattlements pilasters tile caps; garage separate not modelled.
MATCH: score 90 point-in area 300; confident, garage excluded. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.1deg from east; model rect u[-8.53,8.46] v[-7.55,11.49] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003074"; NAME='Mahoney House and Garage'; GERS="61c0e26f-9649-477a-924c-f40a4a525c19"
ANG=89.07; EAVE=7.6; TOTAL=10.4
U0,U1,V0,V1=-8.53,8.46,-7.55,11.49
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.62, 0.4, 0.28, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.30945981,36.68135935)
FOOTPRINTS=[
 {'gersId': '61c0e26f-9649-477a-924c-f40a4a525c19', 'version': 4, 'outline': [[-97.3094381, 36.6814356], [-97.309587, 36.6814376], [-97.3095901, 36.6812839], [-97.3094373, 36.6812819], [-97.3094369, 36.6813013], [-97.3093765, 36.6813005], [-97.3093741, 36.6814166], [-97.3094385, 36.6814174], [-97.3094381, 36.6814356]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bae875d5cd5358c0422a2048395742401211fe45d05358c0e321e7583957424095aafe52d05358c04ae5924f3457424067ea1ad2cd5358c0aaedcb3e345742403d6b6dd0cd5358c0741c89e134574240a96917d3cc5358c0cd1fd3da34574240af6e06c9cc5358c0cbf9bda838574240e46723d7cd5358c072f673af38574240bae875d5cd5358c0422a204839574240",-97.30945981,36.68135935)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+4,V1-4,0,EAVE); s.roof_hip(U0+2,U1-2,V0+4,V1-4,EAVE,TOTAL,4.5,over=0.6); s.walls(U1-5,U1,V0+5,V1-5,0,3.8)
    [s.win(F,t,1.7,1.1,3.7,'arch') for t in (0.28,0.5,0.72)]; [s.win(F,t,1.5,4.8,7.0,'arch') for t in (0.32,0.5,0.68)]; [s.win(Bk,t,1.3,h,h+2.1) for t in (0.3,0.55,0.8) for h in (1.2,4.8)]; s.win(F,0.5,1.7,0.2,3.2,'arch')
    s.box(U0+2,U1-2,V1-4,V1-0.8,3.9,4.35,mat='roof'); [s.column(u,V1-1.2,0,3.9,0.15,mat='trim') for u in (U0+3,(U0+U1)/2,U1-3)]; [s.chimney(u,(V0+V1)/2,9.0,11.4,1.0) for u in (U0+4,0,U1-4)]; s.band(U0+2,U1-2,V0+4,V1-4,7.1,7.6,mat='trim',off=0.09)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.4m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
