#!/usr/bin/env python3
"""Parriott, Foster B., House (02000971), 2216 E. 30th St., Tulsa.
Evidence: Plantation-inspired Colonial Revival three-story red-brick house, cut-stone trim, slate hipped roof with dropped cross hips, 6/6 and 8/8 wood windows, French doors, one-story hyphens to flanking dependencies, two-story wood porte-cochere, gabled dormers, multi-level east terrace. Photos PDF fetched; text read.
MATCH: nearest 9.3m 219m2; larger 603m2 SE candidate rejected as neighbour/complex-scale without name evidence. Assumptive. identity_held. Score 30.7, dist 9.3m, area 219m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -13.9deg, u -7.7..8.7m, v -14.0..9.5m, front facade at +v. Fill ratio 0.56.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02000971"; NAME='Parriott, Foster B., House'; GERS="7e43766c-22a2-48a6-819d-cc74157c5ee0"
ANG=-13.91; EAVE=10.0; TOTAL=13.2
U0=-7.73; U1=8.74; V0=-14.04; V1=9.51
WALL=[0.55, 0.25, 0.18, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-95.96010971,36.12016269)
FOOTPRINTS=[{'gersId': '7e43766c-22a2-48a6-819d-cc74157c5ee0', 'version': 4, 'outline': [[-95.9601853, 36.1202053], [-95.9602307, 36.1200562], [-95.9601413, 36.1200384], [-95.9600996, 36.1201753], [-95.9600111, 36.1201577], [-95.9599899, 36.1202272], [-95.9601012, 36.1202493], [-95.9601186, 36.1201921], [-95.9601853, 36.1202053]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000066660bad73fd57c0272724e3620f42405f47776b74fd57c04d5766005e0f42407ec27ef472fd57c0d021156b5d0f4240c6b9974572fd57c0bca47be7610f4240029365d270fd57c069eed753610f4240613f7a7970fd57c07a0bda9a630f42406cb64d4c72fd57c0f66e3d54640f424001d2489572fd57c0685e6974620f424066660bad73fd57c0272724e3620f4240",-95.96010971,36.12016269)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    UVPTS=[(-7.73,2.94),(-7.73,-14.04),(0.55,-14.02),(0.55,1.57),(8.74,1.60),(8.74,9.51),(-1.56,9.48),(-1.56,2.96)]
    s.prism(UVPTS,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=5.27,over=0.3)
    # Stage 2: openings/bay rhythm
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.2,0.9,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.2,0.9,3.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.2,0.9,3.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.2,0.9,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.2,4.1,6.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.2,4.1,6.6,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.2,4.1,6.6,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.2,4.1,6.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.1,7.3,9.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.1,7.3,9.6,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.1,7.3,9.6,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.1,7.3,9.6,'rect')
    # Stage 3: materials/refinement/features
    for t in (0.2,0.5,0.8): s.dormer(U0+t*(U1-U0),V1-1.8,'N',10.0,w=1.4,h=1.7)
    s.box(cx-2.6,cx+2.6,V1,V1+3.4,0,6.8,mat='trim')
    s.roof_hip(cx-2.6,cx+2.6,V1,V1+3.4,6.8,8.2,inset=1.6,over=0.3)
    for u in (cx-2.3,cx+2.3): s.column(u,V1+3.1,0,6.8,0.16)
    s.win(F,0.5,1.8,0.2,3.2,'door'); s.steps(F,0.5,w=3.4,top=0.8,n=4)
    s.chimney(U0+3,cy,10.5,13.6,0.9); s.chimney(U1-3,cy,10.5,13.6,0.9)
    # Stage 5 judge fix: dormer/gable window on front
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 13.2m from nomination stories/form + photo proportion; Overture height 4.031831741333008.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
