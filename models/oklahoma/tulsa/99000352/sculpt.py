#!/usr/bin/env python3
"""Page Memorial Library (99000352), 6 E. Broadway, Sand Spring.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Page Memorial Library, Sand Springs: two/three-story light stucco/brick Classical/Art Deco library, symmetrical front with three tall grouped windows, central entrance up steps, flat roof/parapet with inscription band (lettering not modelled), side windows; photo front.
MATCH: score 90 point-in-footprint area 458 name Sand Springs Cultural & Historical Museum = reuse. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.4deg from east; model rect u[-12.92,12.83] v[-11.09,10.73] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99000352"; NAME='Page Memorial Library'; GERS="60b1886c-07a9-4794-ab35-87864588acff"
ANG=0.38; EAVE=9; TOTAL=10.5
U0,U1,V0,V1=-12.92,12.83,-11.09,10.73
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.35, 0.42, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-96.10990579,36.13992131)
FOOTPRINTS=[
 {'gersId': '60b1886c-07a9-4794-ab35-87864588acff', 'version': 2, 'outline': [[-96.1097626, 36.1398697], [-96.1097633, 36.1399553], [-96.1097778, 36.1399678], [-96.1098457, 36.1399674], [-96.1098462, 36.1400187], [-96.1099647, 36.140018], [-96.1099643, 36.1399677], [-96.1100326, 36.1399674], [-96.1100497, 36.139952], [-96.1100489, 36.1398676], [-96.1100286, 36.1398524], [-96.1100283, 36.1398203], [-96.1097845, 36.1398216], [-96.1097838, 36.1398524], [-96.1097626, 36.1398697]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000bb54b659060758c0c5991540e711424044f3a55c060758c07033260eea114240eb347799060758c01dbf0177ea114240cc4642b6070758c0cac0a673ea114240c1255bb8070758c00aaafc21ec114240ba8d61a9090758c0f86c1d1cec114240900eb4a7090758c088ff2a76ea1142409b9f2cc60a0758c0cac0a673ea114240d19be50d0b0758c0418177f2e91142407d9d8a0a0b0758c090e2772ee7114240fba765b50a0758c03122f6aee61142409b8823b40a0758c090e8afa1e5114240e54691b5060758c01fa397ace51142405ca8a1b2060758c03122f6aee6114240bb54b659060758c0c5991540e7114240",-96.10990579,36.13992131)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+1,U1-1,V0+1,V1-1,0,EAVE); s.box(U0+1,U1-1,V0+1,V1-1,EAVE,EAVE+0.5,mat='roof')
    [s.win(F,t,2.2,4.2,8.0) for t in (0.2,0.5,0.8)]; [s.win(F,t,1.4,1.0,3.2) for t in (0.2,0.8)]; s.win(F,0.5,1.8,0.6,3.4,'door'); [s.win(Rt,t,1.3,h,h+2.2) for t in (0.25,0.5,0.75) for h in (1.2,5.0)]
    s.band(U0+1,U1-1,V0+1,V1-1,8.4,9.0,mat='trim',off=0.1); s.box((U0+U1)/2-4,(U0+U1)/2+4,V1-1.15,V1-0.85,8.0,8.5,mat='accent'); s.steps(F,0.5,w=4.5,top=0.9,n=5)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 10.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
