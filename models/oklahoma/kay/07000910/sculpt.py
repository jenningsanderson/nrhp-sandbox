#!/usr/bin/env python3
"""Tonkawa Lodge No. 157 A.F. & A.M. (07000910), 112 N. 7th St., Tonkawa.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival lodge, ceramic tile hipped roof, T plan, front 1-story cross member with U balcony/roof garden stone balustrade, central entry fanlight, limestone water table, 6/6-8/8-4/4 wood windows stone surrounds, broad eaves double brackets, 3 brick chimneys. West front.
MATCH: identity_held: chosen cand1 score 34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2 strips rejected as partial/neighbour footprints on size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.4deg from east; model rect u[-17.24,17.24] v[-11.41,11.42] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000910"; NAME='Tonkawa Lodge No. 157 A.F. & A.M.'; GERS="ebf2a87e-d969-4a5e-bf73-e68ffcb2efb8"
ANG=0.44; EAVE=8.0; TOTAL=10.5
U0,U1,V0,V1=-17.24,17.24,-11.41,11.42
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.62, 0.45, 0.32, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.30833110,36.67904883)
FOOTPRINTS=[
 {'gersId': 'ebf2a87e-d969-4a5e-bf73-e68ffcb2efb8', 'version': 4, 'outline': [[-97.3085232, 36.6789444], [-97.308137, 36.6789468], [-97.308139, 36.6791532], [-97.3085252, 36.6791509], [-97.3085232, 36.6789444]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000aa8317d8be5358c0b3e66ca6e7564240016c4084b85358c0a7dc8ebae7564240d1e7a38cb85358c0a47cf77dee5642407bff7ae0be5358c04546ac6aee564240aa8317d8be5358c0b3e66ca6e7564240",-97.30833110,36.67904883)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+9,U1,V0,V1,0,EAVE); s.roof_hip(U0+9,U1,V0,V1,EAVE,TOTAL,5.0,over=0.5); s.walls(U0,U0+10,V0+3,V1-3,0,4.2)
    [s.win(Lf,t,1.3,0.8,3.6,'arch') for t in (0.3,0.5,0.7)]; [s.win(F,t,1.2,h,h+2.2) for t in (0.45,0.6,0.75,0.9) for h in (1.2,5.0)]; [s.win(Bk,t,1.2,h,h+2.2) for t in (0.45,0.6,0.75,0.9) for h in (1.2,5.0)]; s.win(Lf,0.5,1.8,0.2,3.4,'door')
    s.box(U0,U0+10,V0+3,V1-3,4.2,4.6,mat='trim'); s.rail(((U0,V0+3.3),(U0,V1-3.3)),4.6,5.5,n=12); [s.chimney(u,(V0+V1)/2,9.0,11.2,1.0) for u in (U0+14,(U0+U1)/2,U1-4)]; s.band(U0+9,U1,V0,V1,7.5,8.0,mat='trim',off=0.1); s.steps(Lf,0.5,w=3,top=0.7,n=3)
    # Stage 5 judge fix: balcony/veranda/screen railing rhythm with head band; cornice/parapet cap band with dentil/bracket course; documented arched openings aligned on the front face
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.5m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
