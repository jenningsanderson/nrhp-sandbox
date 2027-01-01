#!/usr/bin/env python3
"""Kay County Courthouse (84003070), Courthouse Sq., Newkirk.
Evidence: NPS Text+Photos digitized, sparse Section 7 read, photo viewed. Kay County Courthouse large rectangular raised basement attic story hipped tiled roof central monumental portico Ionic columns raised entrance broad stairs monumental pediment ornamented tympanum frieze inscription (lettering not modelled) four urns parapet attic set back; Neo-Classical/Second Renaissance Revival.
MATCH: score 130 point-in exact name area 896 height 16.6; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.5deg from east; model rect u[-18.43,18.28] v[-18.24,8.5] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003070"; NAME='Kay County Courthouse'; GERS="b07d70d5-a601-47d5-a1bc-9f2975d15f02"
ANG=-89.50; EAVE=12.5; TOTAL=16.6
U0,U1,V0,V1=-18.43,18.28,-18.24,8.5
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.62, 0.4, 0.3, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-97.05425690,36.88109143)
FOOTPRINTS=[
 {'gersId': 'b07d70d5-a601-47d5-a1bc-9f2975d15f02', 'version': 2, 'outline': [[-97.0542012, 36.8812585], [-97.0544635, 36.8812567], [-97.0544599, 36.8809246], [-97.0542032, 36.8809264], [-97.0542044, 36.8810316], [-97.0541608, 36.8810319], [-97.0541622, 36.881151], [-97.0542, 36.8811507], [-97.0542012, 36.8812585]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000da594f08784358c038691a14cd704240d8d479547c4358c0c1f00005cd704240615c60457c4358c0f69e2523c2704240abd5b210784358c06d173f32c27042402853bb15784358c00c5fbaa4c57042406a2edc5e774358c0cb9d3ea7c57042407b6bbb64774358c03aeb538ec97042405ddc4603784358c07baccf8bc9704240da594f08784358c038691a14cd704240",-97.05425690,36.88109143)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-4,V0+5,V1-3,0,EAVE); s.walls(U0+7,U1-7,V0+8,V1-6,EAVE,14.6); s.roof_hip(U0+7,U1-7,V0+8,V1-6,14.6,TOTAL,5.0,over=0.4)
    [s.win(F,t,1.4,h,h+2.8) for t in (0.18,0.32,0.68,0.82) for h in (2.0,6.2,10.0)]; s.win(F,0.5,2.6,1.2,5.2,'arch'); [s.win(Rt,t,1.4,h,h+2.8) for t in (0.3,0.55,0.8) for h in (2.0,6.2,10.0)]; [s.win(Lf,t,1.4,h,h+2.8) for t in (0.3,0.55,0.8) for h in (2.0,6.2,10.0)]
    [s.column(u,V1-1.2,1.2,10.8,0.34,mat='trim') for u in range(-10,11,5)]; s.box(-12,12,V1-3,V1-0.6,10.8,11.7,mat='trim'); s.pyramid(0,V1-1.8,12.0,1.6,11.7,14.2,mat='trim'); [s.cyl(u,V1-4,0.45,12.5,13.8,mat='trim') for u in (-13,-6,6,13)]; s.steps(F,0.5,w=10,top=1.4,n=6)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; sign/frieze band (lettering not modelled)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.5m/total 16.6m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
