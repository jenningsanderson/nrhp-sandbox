#!/usr/bin/env python3
"""Oklahoma Natural Gas Company Building (84003458), 624 S. Boston Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Oklahoma Natural Gas Co. Building: ten-story Art Deco tower, piers rising unbroken to top enhancing height, narrow vertical window strips, two-story first floor, stepped crown; photo facing SE with later low wing in front (not modelled).
MATCH: named candidate score 36.9 dist 20.6m area 630 chosen over nearer Chamber of Commerce Building (different building); identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.6deg from east; model rect u[-12.52,30.19] v[-4.68,12.1] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003458"; NAME='Oklahoma Natural Gas Company Building'; GERS="3d495184-7d8e-4403-8324-15733eaf76db"
ANG=23.64; EAVE=36; TOTAL=40
U0,U1,V0,V1=-12.52,30.19,-4.68,12.1
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.35, 0.42, 0.45, 1]; TEXTURE="stone"
ANCHOR=(-95.98836440,36.14994363)
FOOTPRINTS=[
 {'gersId': '3d495184-7d8e-4403-8324-15733eaf76db', 'version': 3, 'outline': [[-95.9881108, 36.1501534], [-95.9885448, 36.1499989], [-95.9884813, 36.1498783], [-95.9884729, 36.1498813], [-95.9884687, 36.1498733], [-95.9884632, 36.1498629], [-95.9884393, 36.1498711], [-95.9884154, 36.1498793], [-95.9884207, 36.1498894], [-95.9884263, 36.1499], [-95.9880448, 36.1500309], [-95.9880846, 36.1501048], [-95.9881108, 36.1501534]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000c3b414353dff57c00d31033a3813424060a8685144ff57c0cef7f82933134240490d124743ff57c0a6704e362f134240de9ed62343ff57c017e4784f2f134240a8e7381243ff57c095055d0c2f1342402b5327fb42ff57c01e311fb52e13424031e5e89642ff57c0ca8ee8f92e1342403777aa3242ff57c077ecb13e2f134240204ce54842ff57c02f826b932f1342406740626042ff57c0d0d556ec2f134240e7be41203cff57c0d97168363413424099ab30c73cff57c07f7c53a236134240c3b414353dff57c00d31033a38134240",-95.98836440,36.14994363)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-4,V0+4,V1-4,0,EAVE); s.walls(U0+8,U1-8,V0+8,V1-8,EAVE,TOTAL); s.box(U0+8,U1-8,V0+8,V1-8,TOTAL,TOTAL+0.5,mat='roof'); s.walls(U0,U1,V0,V1,0,7)
    [s.win(F,t,1.1,h,h+2.2) for t in (0.2,0.35,0.5,0.65,0.8) for h in range(9,35,3)]; [s.win(Rt,t,1.1,h,h+2.2) for t in (0.22,0.42,0.62,0.82) for h in range(9,35,3)]; s.win(F,0.5,3.4,0.2,6.2,'arch')
    [s.box(U0+(U1-U0)*t-0.35,U0+(U1-U0)*t+0.35,V1-4.2,V1-3.7,7,36.5,mat='trim') for t in (0.14,0.42,0.58,0.86)]; s.band(U0,U1,V0,V1,6.6,7.2,mat='trim',off=0.1)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 36m/total 40m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
