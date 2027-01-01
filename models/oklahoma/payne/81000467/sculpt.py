#!/usr/bin/env python3
"""Citizens Bank Building (81000467), 107 E. 9th St., Stillwater.
Evidence: Citizens Bank Building one-story red rock-faced sandstone, brick west party wall, south facade arcade of three round-headed openings (window-door-window) with colored-glass lunettes, limestone keystones, strong entablature/cornice, horizontal stone courses. Text read, photo viewed. Footprint merges bank with smaller buildings east.
MATCH: point-in score90 area930.7 40x23m merged block; bank modelled on west portion - identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 40.4m at 180.1deg, v depth 23.4m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000467"; NAME='Citizens Bank Building'; GERS="fe38b873-ccc7-47e0-bc2c-d4c026818abb"
ANG=180.12; EAVE=5.6; TOTAL=6.5; W=40.42; D=23.36
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="stone"
ANCHOR=(-97.05822142,36.11280432)
FOOTPRINTS=[{'gersId': 'fe38b873-ccc7-47e0-bc2c-d4c026818abb', 'version': 2, 'outline': [[-97.0584468, 36.1129089], [-97.0584426, 36.1126976], [-97.0579968, 36.1127014], [-97.0579995, 36.1129094], [-97.0584468, 36.1129089]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000093a3a597bd4358c0b37680cc730e42405eec0786bd4358c0392bfddf6c0e424073d13538b64358c0519bddff6c0e4240cceb8843b64358c09b34b2d0730e424093a3a597bd4358c0b37680cc730e4240",-97.05822142,36.11280432)
T,_th=uv_transform(ANG)
U0=-20.18; U1=20.24; V0=-11.60; V1=11.75; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U0+W*.42,V0,V1,0,EAVE)
    s.box(U0-.25,U0+W*.42+.25,V0-.25,V1+.25,EAVE,TOTAL,mat='roof')
    s.walls(U0+W*.42,U1,V0+D*.15,V1,0,4.2)
    s.box(U0+W*.42,U1,V0+D*.15,V1,4.2,4.55,mat='roof')
    # Stage 2: openings/features
    for t in (.18,.5,.82): s.win(((U0,V1),(U0+W*.42,V1)),t,2.3,.7,4.3,'arch')
    s.win(((U0,V1),(U0+W*.42,V1)),.5,1.5,.1,3.4,'door')
    for t in (.3,.6): s.win(Lf,t,1.1,1.4,3.6,'arch')
    # Stage 3: materials/refinement
    s.band(U0,U0+W*.42,V0,V1,4.85,5.6,mat='trim',off=.14)
    s.band(U0,U0+W*.42,V0,V1,.0,.55,mat='trim',off=.08)
    s.box(U0+W*.1,U0+W*.32,V1-.05,V1+.18,5.65,6.15,mat='trim')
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.5m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
