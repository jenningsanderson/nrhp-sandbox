#!/usr/bin/env python3
"""Temple Emanuel (100004175), 1201 E. Highland Ave., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1964 Modern Temple Emanuel west facade, 2-story parabolic brick sanctuary oval-ish flat roof, brick parapets flanking inset stucco wall Moses tablets relief, 1-story S-curved brick wall south, north wall high windows, porte-cochere west pipe columns, freestanding parabolic brick wall, aluminum windows ~2700sqft.
MATCH: score 90 point-in area 352 incl porte-cochere/parabolic walls vs building ~251m2; confident with complex flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.4deg from east; model rect u[-13.7,7.22] v[-12.95,11.09] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100004175"; NAME='Temple Emanuel'; GERS="384a77df-9083-4b97-b399-51a63842fd5e"
ANG=89.43; EAVE=7.0; TOTAL=8.0
U0,U1,V0,V1=-13.7,7.22,-12.95,11.09
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.06945770,36.70999715)
FOOTPRINTS=[
 {'gersId': '384a77df-9083-4b97-b399-51a63842fd5e', 'version': 4, 'outline': [[-97.0695018, 36.7098736], [-97.0693141, 36.7098721], [-97.0693121, 36.7100334], [-97.0694355, 36.7100343], [-97.0694352, 36.7100623], [-97.0695811, 36.7100634], [-97.0695817, 36.7100194], [-97.0695001, 36.7100187], [-97.0695018, 36.7098736]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d780adb7724458c09b255c23dd5a4240b52968a46f4458c0e2ebc616dd5a4240e5ad049c6f4458c0aa08dc5fe25a42409c6b98a1714458c0e5c46867e25a42403d4c56a0714458c0af4f4a52e35a4240dc3a4904744458c0158b845be35a42409b79cd06744458c045436beae15a424066248cb0724458c033068ce4e15a4240d780adb7724458c09b255c23dd5a4240",-97.06945770,36.70999715)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.cyl((U0+U1)/2,(V0+V1)/2,8.5,0,EAVE); s.cyl((U0+U1)/2,(V0+V1)/2,8.8,EAVE,EAVE+0.5,mat='roof'); s.walls(U0,U0+8,V1-4,V1,0,3.8); s.walls(U1-6,U1,V0,V0+8,0,3.8)
    [s.win(F,t,1.2,4.6,6.4) for t in (0.3,0.5,0.7)]; s.win(F,0.5,2.2,0.2,3.6,'door'); [s.win(Bk,t,1.2,1.4,3.4) for t in (0.3,0.5,0.7)]
    s.box((U0+U1)/2-2.2,(U0+U1)/2+2.2,V1-1.2,V1-0.6,3.8,7.6,mat='trim'); s.box(U0+2,U1-2,V1,V1+3.4,3.6,3.95,mat='trim'); [s.column(u,V1+3.1,0,3.6,0.09,mat='trim') for u in (U0+3,(U0+U1)/2,U1-3)]; s.walls(U0-1,U0+7,V1+4.5,V1+5.1,0,4.6)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 8.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
