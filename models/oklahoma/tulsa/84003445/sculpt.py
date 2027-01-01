#!/usr/bin/env python3
"""Southwestern Bell Main Dial Building (84003445), 424 Detroit Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Southwestern Bell Main Dial Building: light brown brick Art Deco, first-floor large arched windows in terra-cotta frames, terra-cotta quoins/ornament/pinnacles, vertical piers, setback crown; photo facing NW shows ~10-story tower over 2-story base (1924 base framed for 7 more).
MATCH: point-in First Baptist mega-footprint rejected as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424 Detroit Ave, size/form converge - identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.2deg from east; model rect u[-25.39,17.85] v[-13.98,9.32] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003445"; NAME='Southwestern Bell Main Dial Building'; GERS="2583a3e1-92fb-4ca8-9c6b-898d1cae893e"
ANG=23.22; EAVE=34; TOTAL=38
U0,U1,V0,V1=-25.39,17.85,-13.98,9.32
WALL=[0.62, 0.46, 0.36, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.72, 0.55, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-95.98693498,36.15282502)
FOOTPRINTS=[
 {'gersId': '2583a3e1-92fb-4ca8-9c6b-898d1cae893e', 'version': 3, 'outline': [[-95.9868216, 36.1529563], [-95.9872354, 36.1528119], [-95.987132, 36.1526187], [-95.9866912, 36.1527725], [-95.9867947, 36.1529657], [-95.9868216, 36.1529563]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000021bfc81528ff57c0cc1b711294134240061d63dd2eff57c0467820578f1342407235b22b2dff57c007a172028913424010d0d8f225ff57c0349d9d0c8e1342406f17f5a427ff57c073744b619413424021bfc81528ff57c0cc1b711294134240",-95.98693498,36.15282502)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-3,V0+3,V1-3,0,EAVE); s.box(U0+3,U1-3,V0+3,V1-3,EAVE,EAVE+0.6,mat='roof'); s.walls(U0,U1,V0,V1,0,8)
    [s.win(F,t,2.4,0.4,6.5,'arch') for t in (0.12,0.28,0.44,0.6,0.76,0.9)]; [s.win(F,t,1.2,h,h+2.0) for t in (0.12,0.24,0.36,0.48,0.6,0.72,0.84,0.94) for h in range(10,33,3)]; [s.win(Rt,t,1.2,h,h+2.0) for t in (0.15,0.35,0.55,0.75,0.9) for h in range(10,33,3)]
    s.band(U0,U1,V0,V1,7.6,8.3,mat='trim',off=0.1); [s.pyramid(U0+(U1-U0)*t,V1-3,0.8,0.8,34,37.5) for t in (0.1,0.5,0.9)]; s.band(U0+3,U1-3,V0+3,V1-3,32.4,34.0,mat='trim',off=0.12)
    # Stage 5 judge fix: documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 34m/total 38m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
