#!/usr/bin/env python3
"""Clapp-Cunningham Building (84003112), 1021 Manvel Ave., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). Two-story red brick Victorian Clapp-Cunningham, east front halves each own entrance, south recessed angled doorway, canvas awnings, central open stair, six arched windows front grouped threes, nine arched south side, parapet scrolled red tile molding (photo).
MATCH: NRHP point ~500m east of Manvel Ave; corrected point in this footprint (score-equivalent point-in/near), identity_held corrected-point; GERS 034db31d-1dc8-4544-b4e2-a29e9f44a95e v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -21.65..21.65 v -8.47..8.46, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003112"; NAME="Clapp-Cunningham Building"; GERS="034db31d-1dc8-4544-b4e2-a29e9f44a95e"
ANG=0.00; EAVE=7.6; TOTAL=8.5
U0=-21.65; U1=21.65; V0=-8.47; V1=8.46
WALL=[0.58, 0.31, 0.25, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-96.88110015,35.69965473)
FOOTPRINTS=[{'gersId': '034db31d-1dc8-4544-b4e2-a29e9f44a95e', 'version': 2, 'outline': [[-96.8808651, 35.6997313], [-96.8813396, 35.6997218], [-96.8813352, 35.6995781], [-96.8808607, 35.6995877], [-96.8808651, 35.6997313]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000042c0318603858c069be94cb90d94140ddaa35de673858c02da6e37b90d941401234c1cb673858c0b83f72c68bd941403ab58e05603858c08917fa168cd94140042c0318603858c069be94cb90d94140",-96.88110015,35.69965473)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.056,1.0,1.05,2.95); s.win(Lf,0.056,1.0,4.15,6.95)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,6.95)
    s.win(Lf,0.278,1.0,1.05,2.95); s.win(Lf,0.278,1.0,4.15,6.95)
    s.win(Lf,0.389,1.0,1.05,2.95); s.win(Lf,0.389,1.0,4.15,6.95)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,6.95)
    s.win(Lf,0.611,1.0,1.05,2.95); s.win(Lf,0.611,1.0,4.15,6.95)
    s.win(Lf,0.722,1.0,1.05,2.95); s.win(Lf,0.722,1.0,4.15,6.95)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,6.95)
    s.win(Lf,0.944,1.0,1.05,2.95); s.win(Lf,0.944,1.0,4.15,6.95)
    s.win(Rt,0.056,1.0,1.05,2.95); s.win(Rt,0.056,1.0,4.15,6.95)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,6.95)
    s.win(Rt,0.278,1.0,1.05,2.95); s.win(Rt,0.278,1.0,4.15,6.95)
    s.win(Rt,0.389,1.0,1.05,2.95); s.win(Rt,0.389,1.0,4.15,6.95)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,6.95)
    s.win(Rt,0.611,1.0,1.05,2.95); s.win(Rt,0.611,1.0,4.15,6.95)
    s.win(Rt,0.722,1.0,1.05,2.95); s.win(Rt,0.722,1.0,4.15,6.95)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,6.95)
    s.win(Rt,0.944,1.0,1.05,2.95); s.win(Rt,0.944,1.0,4.15,6.95)
    s.win(Bk,0.056,1.0,1.05,2.95); s.win(Bk,0.056,1.0,4.15,6.95)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,6.95)
    s.win(Bk,0.278,1.0,1.05,2.95); s.win(Bk,0.278,1.0,4.15,6.95)
    s.win(Bk,0.389,1.0,1.05,2.95); s.win(Bk,0.389,1.0,4.15,6.95)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,6.95)
    s.win(Bk,0.611,1.0,1.05,2.95); s.win(Bk,0.611,1.0,4.15,6.95)
    s.win(Bk,0.722,1.0,1.05,2.95); s.win(Bk,0.722,1.0,4.15,6.95)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,6.95)
    s.win(Bk,0.944,1.0,1.05,2.95); s.win(Bk,0.944,1.0,4.15,6.95)
    for i in range(6):
     t=(i+0.5)/6; s.win(F,t,1.0,4.35,7.1,'arch')
    for i in range(9):
     t=(i+0.5)/9; s.win(S,t,1.0,4.35,7.1,'arch')
    for t in (0.25,0.75):
     s.win(F,t,1.4,0.25,3.3,'door'); s.box(U1,U1+1.5,V0+(V1-V0)*t-2.6,V0+(V1-V0)*t+2.6,3.45,3.62,mat='trim')
    s.win(F,0.5,1.1,0.25,3.3,'door')
    s.band(U0,U1,V0,V1,7.6,8.35,mat='trim',off=0.13)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry steps at central door
    import math as _math
    _F = E; _Bk = W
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.5m from nomination form, photo proportion and footprint height 5.165246963500977.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
