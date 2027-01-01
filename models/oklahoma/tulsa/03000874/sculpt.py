#!/usr/bin/env python3
"""Cain's Dancing Academy (03000874), 423 N. Main, Tulsa.
Evidence: One-story rectangular sandstone/brick dance academy/ballroom, pitched roof behind unusual tall parapet with merlons (castellated), painted white with dark green trim, neon 'CAIN'S BALLROOM DANCING' parapet sign and 'CAIN'S' roof sign (lettering not modelled), boarded/glass-block windows, green cloth canopies over front doors. Text read.
MATCH: REJECTED nearest 93m2 (23m, too small for ballroom); chose 1240m2 rectangular hall 31m W by size/address convergence on N Main. identity_held. Score 9.2, dist 30.8m, area 1240m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 113.5deg, u -21.2..20.7m, v -23.3..14.9m, front facade at +v. Fill ratio 0.78.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000874"; NAME="Cain's Dancing Academy"; GERS="64d90c01-af35-4d44-846c-b3deb7b2bf13"
ANG=113.53; EAVE=6.2; TOTAL=8.0
U0=-21.17; U1=20.65; V0=-23.26; V1=14.94
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.3, 0.32, 0.3, 1]; ACCENT=[0.1, 0.3, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-95.99405215,36.16081608)
FOOTPRINTS=[{'gersId': '64d90c01-af35-4d44-846c-b3deb7b2bf13', 'version': 3, 'outline': [[-95.993742, 36.160764], [-95.993906, 36.1610702], [-95.994195, 36.1609693], [-95.9941562, 36.1608968], [-95.9940726, 36.160926], [-95.9940419, 36.1608687], [-95.994227, 36.160804], [-95.9941107, 36.1605869], [-95.9940241, 36.1606171], [-95.994046, 36.1606578], [-95.993742, 36.160764]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000058aa0b7899ff57c0e42f2dea931442401553e9279cff57c01aaec4f29d14424031b610e4a0ff57c07b945ba49a14424067875341a0ff57c0fa032f449814424061b6aee29eff57c0be89213999144240a3d6ea619eff57c09bb97658971442403673486aa1ff57c07288b83995144240a2467c829fff57c040d58d1c8e144240e53b42179eff57c0d5d6e3198f1442400e2e1d739eff57c0756c4e6f9014424058aa0b7899ff57c0e42f2dea93144240",-95.99405215,36.16081608)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(F,t,1.3,1.0,3.8,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Bk,t,1.3,1.0,3.8,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.3,1.0,3.8,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.3,1.0,3.8,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0,U1,V1-0.35,V1+0.15,6.2,8.0,mat='wall')
    for i in range(13):
     u=U0+(i+0.5)*(U1-U0)/13; s.box(u-0.55,u+0.55,V1-0.3,V1+0.2,8.0,8.75,mat='wall')
    s.box(cx-6,cx+6,V1+0.2,V1+0.55,6.7,7.7,mat='accent')
    s.box(cx-3,cx+3,cy-0.3,cy+0.3,8.0,9.3,mat='accent')
    for t in (0.25,0.5,0.75):
     s.win(F,t,1.6,0.2,3.2,'door'); s.box(U0+t*(U1-U0)-1.2,U0+t*(U1-U0)+1.2,V1,V1+1.1,3.35,3.6,mat='accent')
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled)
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.0m from nomination stories/form + photo proportion; Overture height 4.28705358505249.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
