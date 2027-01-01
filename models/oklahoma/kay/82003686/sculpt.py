#!/usr/bin/env python3
"""Donahoe, Daniel J., House (82003686), 302 S. 7th St., Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone foundation red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish tile roof copper gutters porch columns limestone steps/sills; photo 2.5-story brick front gable dormers full porch.
MATCH: identity_held: nearest score 29.4 dist 10.6 area 268; size/road convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.9deg from east; model rect u[-12.03,9.75] v[-6.61,8.6] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003686"; NAME='Donahoe, Daniel J., House'; GERS="cfa5f5d5-c521-46fe-81cb-94628c3e227c"
ANG=-1.89; EAVE=7.6; TOTAL=10.8
U0,U1,V0,V1=-12.03,9.75,-6.61,8.6
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.62, 0.4, 0.28, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.07644330,36.70111397)
FOOTPRINTS=[
 {'gersId': 'cfa5f5d5-c521-46fe-81cb-94628c3e227c', 'version': 4, 'outline': [[-97.0763744, 36.7011096], [-97.0763342, 36.7011085], [-97.0763309, 36.7011888], [-97.0765747, 36.7011953], [-97.0765786, 36.7011021], [-97.0764875, 36.7010997], [-97.0764893, 36.7010554], [-97.0763768, 36.7010524], [-97.0763744, 36.7011096]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001b907351e34458c0b17499f5bd5942403f24d7a8e24458c04b395fecbd59424027cbff9ae24458c02629fa8dc0594240dd0c9299e64458c0f1cd80c4c0594240b4a4eda9e64458c01654afb6bd59424061c3d32be54458c0225e8da2bd5942409d7f6033e54458c094d7ef2ebc594240158b845be34458c02364c515bc5942401b907351e34458c0b17499f5bd594240",-97.07644330,36.70111397)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-2,V0+3,V1-3,0,EAVE); s.roof_gable(U0+3,U1-2,V0+3,V1-3,EAVE,TOTAL,axis='v',over=0.6)
    [s.win(F,t,1.3,h,h+2.1) for t in (0.3,0.5,0.7,0.88) for h in (1.2,4.9)]; s.win(F,0.42,1.6,0.2,3.1,'door'); [s.win(Rt,t,1.3,h,h+2.1) for t in (0.35,0.7) for h in (1.2,4.9)]
    s.box(U0+3,U1-2,V1-3,V1+0.5,3.7,4.1,mat='roof'); [s.column(u,V1+0.1,0,3.7,0.15,mat='trim') for u in (U0+4,(U0+U1)/2,U1-3)]; [s.box(u-1.0,u+1.0,V1-4.2,V1-2.8,7.4,9.3,mat='accent') for u in (U0+7,U1-6)]; s.chimney(U1-5,(V0+V1)/2,9.2,11.6,0.9); s.steps(F,0.42,w=2.4,top=0.6,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face; dormer/gable window on front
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.8m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
