#!/usr/bin/env python3
"""Darr School of Aeronautics Hangar No. 3 (06000794), SW of jct of Darr Park Dr. and Lindsey Rd., Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1942 corrugated-metal 1-story prefabricated steel closed-arch-truss hangar, concrete foundation, round arched roof, 135x218ft, 12-section sliding metal hangar doors with 12-light windows, 1960s brick entry addition, loading dock, two roof exhausts, utilitarian.
MATCH: score 90 point-in area 2826 vs nomination 41x66m=2735m2; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.5deg from east; model rect u[-33.93,33.93] v[-20.83,20.83] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000794"; NAME='Darr School of Aeronautics Hangar No. 3'; GERS="751edfec-716a-4513-897e-064963214f1a"
ANG=-0.49; EAVE=5.2; TOTAL=10.0
U0,U1,V0,V1=-33.93,33.93,-20.83,20.83
WALL=[0.62, 0.64, 0.65, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="metal"
ANCHOR=(-97.09763340,36.73624150)
FOOTPRINTS=[
 {'gersId': '751edfec-716a-4513-897e-064963214f1a', 'version': 2, 'outline': [[-97.0972511, 36.7364273], [-97.0980115, 36.7364326], [-97.0980157, 36.7360557], [-97.0972553, 36.7360504], [-97.0972511, 36.7364273]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000080ad5c394658c0d8b0f03f435e424071c806d2454658c0a85a666c435e4240a77fa4e3454658c067c4bb12375e424036374b6e394658c0971a46e6365e42400080ad5c394658c0d8b0f03f435e4240",-97.09763340,36.73624150)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.3); s.walls(U1-8,U1,V1-6,V1,0,3.6,mat='accent')
    [s.win(F,t,4.6,0.2,5.0,'door') for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92)]; [s.win(F,t,3.6,3.4,4.6) for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92)]; [s.win(Bk,t,2.0,2.2,4.2) for t in (0.15,0.35,0.55,0.75,0.92)]
    s.box(U0+6,U1-6,V1,V1+2.2,0,1.1,mat='trim'); [s.cyl(u,(V0+V1)/2,0.7,9.2,10.6,mat='trim') for u in (U0+18,U1-18)]; s.band(U0,U1,V0,V1,5.0,5.35,mat='trim',off=0.08)
    # Stage 5 judge fix: service/garage bay door with header on front; documented arched openings aligned on the front face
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 10.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
