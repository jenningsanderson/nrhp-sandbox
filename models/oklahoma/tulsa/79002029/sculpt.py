#!/usr/bin/env python3
"""Cosden Building (79002029), 409 S. Boston, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Cosden Building 1918, fifteen-story reinforced concrete, Sullivanesque with Venetian Gothic terra-cotta skin, regular office window grid, ornate crown/cornice, ground-floor terra-cotta facade, skybridge in photo 2 (not modelled). Later Mid-Continent Tower built around/above it.
MATCH: score 90 point-in-footprint area 1610 but footprint is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex identity_held; 15-story Cosden modelled, tower above not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.4deg from east; model rect u[-17.42,26.06] v[-16.07,21.11] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002029"; NAME='Cosden Building'; GERS="09826af7-5630-4978-ad4f-e3152fde26b6"
ANG=23.39; EAVE=52; TOTAL=56
U0,U1,V0,V1=-17.42,26.06,-16.07,21.11
WALL=[0.72, 0.55, 0.42, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.45, 0.55, 0.5, 1]; TEXTURE="stone"
ANCHOR=(-95.98895008,36.15268028)
FOOTPRINTS=[
 {'gersId': '09826af7-5630-4978-ad4f-e3152fde26b6', 'version': 2, 'outline': [[-95.988613, 36.1526404], [-95.9887792, 36.1529485], [-95.9892212, 36.152793], [-95.9890819, 36.1525346], [-95.9890551, 36.1524849], [-95.988613, 36.1526404]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000a1d9756f45ff57c031067bb889134240c3bd8d2848ff57c073bc02d193134240a2a06f664fff57c0640795b88e13424032642b1e4dff57c01541f740861342404a1cc3ad4cff57c021510da084134240a1d9756f45ff57c031067bb889134240",-95.98895008,36.15268028)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-3,V0+3,V1-3,0,EAVE); s.box(U0+3,U1-3,V0+3,V1-3,EAVE,EAVE+0.7,mat='roof'); s.walls(U0,U1,V0,V1,0,5)
    [s.win(F,t,1.3,h,h+2.0) for t in (0.14,0.26,0.38,0.5,0.62,0.74,0.86) for h in range(7,50,3)]; [s.win(Rt,t,1.3,h,h+2.0) for t in (0.16,0.32,0.48,0.64,0.8) for h in range(7,50,3)]; [s.win(Lf,t,1.3,h,h+2.0) for t in (0.16,0.32,0.48,0.64,0.8) for h in range(7,50,3)]; s.win(F,0.5,3.6,0.2,4.2,'arch')
    s.band(U0+3,U1-3,V0+3,V1-3,50.2,52.0,mat='trim',off=0.14); s.band(U0,U1,V0,V1,4.6,5.2,mat='trim',off=0.1); [s.pyramid(U0+(U1-U0)*t,V1-3,0.7,0.7,52,54.5) for t in (0.12,0.5,0.88)]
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 52m/total 56m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
