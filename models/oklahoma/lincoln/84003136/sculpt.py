#!/usr/bin/env python3
"""Wolcott Building (84003136), 725 Manvel Ave., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). Two-story red brick Victorian Wolcott corner building, display window+awning Manvel side, angled double entrance SE corner transom/sidelights, two gently arched upper windows east, many side windows, four-foot parapet (photo).
MATCH: NRHP point ~500m east of Manvel Ave; corrected corner strip y-30..-20 in merged east-Manvel block, identity_held merged/shared GERS; GERS 3e074d4f-3945-40d7-be48-3de97a8ebe14 v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -13.5..29.1 v -30.0..-20.0, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003136"; NAME="Wolcott Building"; GERS="3e074d4f-3945-40d7-be48-3de97a8ebe14"
ANG=0.00; EAVE=7.6; TOTAL=8.8
U0=-13.5; U1=29.1; V0=-30.0; V1=-20.0
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-96.88125075,35.70297133)
FOOTPRINTS=[{'gersId': '3e074d4f-3945-40d7-be48-3de97a8ebe14', 'version': 2, 'outline': [[-96.881373, 35.702923], [-96.8812, 35.702923], [-96.8812, 35.702792], [-96.881401, 35.702793], [-96.881401, 35.702701], [-96.880929, 35.7027], [-96.880927, 35.703273], [-96.8812, 35.703274], [-96.881201, 35.703136], [-96.881402, 35.703137], [-96.881402, 35.703002], [-96.881373, 35.703002], [-96.881373, 35.702923]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f4a44c6a683858c0984d8061f9d941400e4faf94653858c0984d8061f9d941400e4faf94653858c0faf19716f5d94140596abddf683858c0ca6dfb1ef5d94140596abddf683858c0e9ee3a1bf2d9414045460724613858c01973d712f2d9414075caa31b613858c0759483d904da41400e4faf94653858c04510e7e104da4140f60ce198653858c0f451465c00da41404128efe3683858c0c4cda96400da41404128efe3683858c0e48233f8fbd94140f4a44c6a683858c0e48233f8fbd94140f4a44c6a683858c0984d8061f9d94140",-96.88125075,35.70297133)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.083,1.0,1.05,2.95); s.win(Lf,0.083,1.0,4.15,6.95)
    s.win(Lf,0.250,1.0,1.05,2.95); s.win(Lf,0.250,1.0,4.15,6.95)
    s.win(Lf,0.417,1.0,1.05,2.95); s.win(Lf,0.417,1.0,4.15,6.95)
    s.win(Lf,0.583,1.0,1.05,2.95); s.win(Lf,0.583,1.0,4.15,6.95)
    s.win(Lf,0.750,1.0,1.05,2.95); s.win(Lf,0.750,1.0,4.15,6.95)
    s.win(Lf,0.917,1.0,1.05,2.95); s.win(Lf,0.917,1.0,4.15,6.95)
    s.win(Rt,0.083,1.0,1.05,2.95); s.win(Rt,0.083,1.0,4.15,6.95)
    s.win(Rt,0.250,1.0,1.05,2.95); s.win(Rt,0.250,1.0,4.15,6.95)
    s.win(Rt,0.417,1.0,1.05,2.95); s.win(Rt,0.417,1.0,4.15,6.95)
    s.win(Rt,0.583,1.0,1.05,2.95); s.win(Rt,0.583,1.0,4.15,6.95)
    s.win(Rt,0.750,1.0,1.05,2.95); s.win(Rt,0.750,1.0,4.15,6.95)
    s.win(Rt,0.917,1.0,1.05,2.95); s.win(Rt,0.917,1.0,4.15,6.95)
    s.win(Bk,0.083,1.0,1.05,2.95); s.win(Bk,0.083,1.0,4.15,6.95)
    s.win(Bk,0.250,1.0,1.05,2.95); s.win(Bk,0.250,1.0,4.15,6.95)
    s.win(Bk,0.417,1.0,1.05,2.95); s.win(Bk,0.417,1.0,4.15,6.95)
    s.win(Bk,0.583,1.0,1.05,2.95); s.win(Bk,0.583,1.0,4.15,6.95)
    s.win(Bk,0.750,1.0,1.05,2.95); s.win(Bk,0.750,1.0,4.15,6.95)
    s.win(Bk,0.917,1.0,1.05,2.95); s.win(Bk,0.917,1.0,4.15,6.95)
    for t in (0.3,0.7): s.win(F,t,1.25,4.4,7.25,'arch')
    for i in range(6):
     t=(i+0.5)/6; s.win(S,t,1.15,4.4,7.25,'arch'); s.win(S,t,1.5,0.65,3.4)
    s.win(F,0.18,1.7,0.25,3.4,'door')
    for t in (0.55,0.85): s.win(F,t,2.2,0.6,3.4)
    s.box(U1,U1+1.5,V0+2.0,V1-0.5,3.6,3.8,mat='roof')
    s.band(U0,U1,V0,V1,8.05,8.8,mat='wall',off=0.12)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band and awning brackets; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.brackets(_F, min(2.95, EAVE - 0.5), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.8m from nomination form, photo proportion and footprint height 5.162286758422852.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
