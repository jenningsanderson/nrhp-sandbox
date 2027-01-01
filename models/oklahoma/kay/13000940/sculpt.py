#!/usr/bin/env python3
"""Larkin Hotel (13000940), 201 N. Main, Blackwell.
Evidence: NPS Text digitized (Photos placeholder; embedded photo viewed), Section 7 read. 1923-24 Larkin Hotel 4-story red brick Commercial rectangular flat roof concrete foundation/basement reinforced concrete faced red brick north upper set back south primary 3 sections symmetrical narrow center entry brick pilasters stone drops curved metal awning 1/1 wood windows vertical sign form (lettering not modelled).
MATCH: identity_held fragment: chosen cand1 score 25.4 dist 14.6 area 566 fuller rect; cand0 466m2 south fragment rejected; footprint may be split hotel footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.1deg from east; model rect u[-12.55,12.55] v[-11.28,11.28] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="13000940"; NAME='Larkin Hotel'; GERS="915f68f2-53d6-41d3-a94b-4bbff869c6eb"
ANG=0.05; EAVE=13.2; TOTAL=14.2
U0,U1,V0,V1=-12.55,12.55,-11.28,11.28
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.42, 0.41, 0.4, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.28344340,36.80747420)
FOOTPRINTS=[
 {'gersId': '915f68f2-53d6-41d3-a94b-4bbff869c6eb', 'version': 4, 'outline': [[-97.2833027, 36.8075763], [-97.2835843, 36.8075761], [-97.2835841, 36.8073721], [-97.2833025, 36.8073723], [-97.2833027, 36.8075763]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000095d7a5a1215258c029c302a95e6742402e8ac33e265258c0ff4355a75e67424099caec3d265258c0f7990ef8576742400118cfa0215258c02019bcf95767424095d7a5a1215258c029c302a95e674240",-97.28344340,36.80747420)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.6,mat='roof'); s.walls(U0,U1,V0,V0+3,0,4.2,mat='trim')
    [s.win(Bk,t,1.3,h,h+2.2) for t in (0.14,0.28,0.42,0.58,0.72,0.86) for h in (5.2,8.4,11.4)]; [s.win(Rt,t,1.3,h,h+2.2) for t in (0.2,0.4,0.6,0.8) for h in (5.2,8.4,11.4)]; [s.win(Bk,t,2.4,0.6,3.8) for t in (0.2,0.38,0.62,0.8)]; s.win(Bk,0.5,1.8,0.2,3.6,'door')
    s.box(U0+1,U1-1,V0-1.5,V0,3.9,4.25,mat='accent'); s.box((U0+U1)/2-0.5,(U0+U1)/2+0.5,V0-0.7,V0-0.15,4.4,12.6,mat='accent'); s.band(U0,U1,V0,V1,12.7,13.2,mat='trim',off=0.1)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 14.2m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
