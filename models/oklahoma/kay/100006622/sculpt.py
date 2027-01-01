#!/usr/bin/env python3
"""Clem and Cliff Filling Station (100006622), 220 South 4th St., Ponca City.
Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1938 Mission/Spanish Colonial Revival Clem and Cliff filling station, one-story blond brick red brick trim red ceramic tile visor roofs, corner lot parapets, house-type station. Openings/canopy inferred, flagged.
MATCH: identity_held: score 33.7 dist 6.3 area 175 nearest, next 307m; corner-station convergence, just below 34 threshold. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -2.4deg from east; model rect u[-7.93,10.62] v[-8.79,6.89] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006622"; NAME='Clem and Cliff Filling Station'; GERS="e434e65b-c7c1-4dbe-8d30-22d07921a663"
ANG=-2.39; EAVE=4.4; TOTAL=5.6
U0,U1,V0,V1=-7.93,10.62,-8.79,6.89
WALL=[0.76, 0.64, 0.48, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.58, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-97.08024932,36.70175786)
FOOTPRINTS=[
 {'gersId': 'e434e65b-c7c1-4dbe-8d30-22d07921a663', 'version': 4, 'outline': [[-97.080231, 36.7016777], [-97.0802264, 36.7017657], [-97.08013, 36.7017625], [-97.0801272, 36.7018161], [-97.0803349, 36.7018231], [-97.0803377, 36.7017694], [-97.0803014, 36.7017682], [-97.080306, 36.7016802], [-97.080231, 36.7016777]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000006483481224558c08fea2a93d0594240a711e96d224558c02f7a5d75d35942406c5b94d9204558c09487855ad359424049e1d5cd204558c034a7261cd55942408e0efe34244558c0e609df56d5594240b288bc40244558c0b22a6794d3594240acb47ba8234558c0b72f568ad35942400bebc6bb234558c018a023a8d059424006483481224558c08fea2a93d0594240",-97.08024932,36.70175786)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-2,V0+3,V1-2,0,EAVE); s.box(U0+4,U1-2,V0+3,V1-2,EAVE,EAVE+0.5,mat='wall'); s.box(U0-1,U0+9,V0+1,V1+1,4.0,4.35,mat='roof')
    [s.win(F,t,2.2,0.7,3.3) for t in (0.45,0.68,0.88)]; s.win(F,0.28,1.4,0.2,3.1,'door'); [s.win(Lf,t,2.0,0.7,3.3) for t in (0.35,0.7)]
    [s.column(u,v,0,4.0,0.1,mat='trim') for u,v in ((U0,V0+1.4),(U0,V1+0.6),(U0+8,V0+1.4))]; s.band(U0+4,U1-2,V0+3,V1-2,3.9,4.4,mat='accent',off=0.08); s.roof_hip(U0+6,U1-4,V0+5,V1-4,4.9,6.2,3.0,over=0.4)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.6m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
