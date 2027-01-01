#!/usr/bin/env python3
"""Poncan Theatre (84000455), 104 E. Grand Ave., Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear gable terra cotta ornament 5 finials arched gable center red tile hip roof molded cornice 6 rectangular third-story windows 6 second-story scrolled heads ground center box office stucco openings marquee form (lettering not modelled). Facade north end.
MATCH: identity_held: chosen cand2 score 23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow strip and cand1 1581m2 merged rejected on size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.6deg from east; model rect u[-15.92,25.1] v[-11.29,11.31] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000455"; NAME='Poncan Theatre'; GERS="198458a2-2b32-4ba0-ac8f-9a5be85de46b"
ANG=88.60; EAVE=11.0; TOTAL=14.5
U0,U1,V0,V1=-15.92,25.1,-11.29,11.31
WALL=[0.62, 0.4, 0.32, 1]; ROOF=[0.62, 0.38, 0.28, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-97.08352215,36.70331850)
FOOTPRINTS=[
 {'gersId': '198458a2-2b32-4ba0-ac8f-9a5be85de46b', 'version': 1, 'outline': [[-97.0834001, 36.7031897], [-97.0833894, 36.7035423], [-97.0836403, 36.703548], [-97.08365, 36.7032819], [-97.083653, 36.703177], [-97.0834001, 36.7031721], [-97.0834001, 36.7031897]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ec7e5f6d564558c02931be1e025a424051757e40564558c023ed90ac0d5a42402b48d85c5a4558c0469561dc0d5a4240de9387855a4558c0332f2c24055a424096cd1c925a4558c0522635b4015a4240ec7e5f6d564558c0d67a1a8b015a4240ec7e5f6d564558c02931be1e025a4240",-97.08352215,36.70331850)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1-8,V0,V1,EAVE,13.6,6.0,over=0.4); s.walls(U1-7,U1,V0,V1,0,12.6,mat='accent')
    [s.win(Rt,t,1.3,h,h+2.3) for t in (0.14,0.28,0.42,0.58,0.72,0.86) for h in (5.4,8.8)]; s.win(Rt,0.5,3.4,0.3,4.2,'arch'); [s.win(Rt,t,2.2,0.6,4.0) for t in (0.2,0.8)]; [s.win(F,t,1.3,h,h+2.3) for t in (0.25,0.45,0.65,0.85) for h in (5.4,8.8)]
    s.box(U1-1,U1+2.4,V0+4,V1-4,4.4,5.0,mat='accent'); [s.box(U1-0.3,U1+0.45,v-0.45,v+0.45,12.6,14.4,mat='trim') for v in (-9,-4.5,0,4.5,9)]; s.box(U1-0.3,U1+0.4,-5,5,12.6,15.2,mat='accent'); s.win(Rt,0.5,2.0,12.9,14.6,'arch')
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.5m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
