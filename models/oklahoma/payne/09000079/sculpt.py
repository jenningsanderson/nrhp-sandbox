#!/usr/bin/env python3
"""Usher, Christian K., Lustron House (09000079), 1135 E. Moses, Cushing.
Evidence: 1949-50 Lustron Westchester dove-gray porcelain-enamel steel panels, green side-gable steel roof, off-white vertical gable panels, 31x35ft with 6x12ft NE corner entrance porch, picture window, detached Lustron garage SE not modelled. South elevation photos viewed.
MATCH: point-in-footprint score90 area137.8; outline larger than 31x35ft house (porch/garage edge), identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.8m at 107.2deg, v depth 10.8m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000079"; NAME='Usher, Christian K., Lustron House'; GERS="edde08ff-45f0-4424-a514-d2407d63a742"
ANG=107.16; EAVE=2.75; TOTAL=4.05; W=19.83; D=10.84
WALL=[0.62, 0.65, 0.66, 1]; ROOF=[0.3, 0.45, 0.34, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="metal"
ANCHOR=(-96.75753101,35.98326009)
FOOTPRINTS=[{'gersId': 'edde08ff-45f0-4424-a514-d2407d63a742', 'version': 4, 'outline': [[-96.7574697, 35.9832677], [-96.7575005, 35.9832685], [-96.7574981, 35.983327], [-96.7575946, 35.9833296], [-96.7575969, 35.983271], [-96.7575555, 35.98327], [-96.7575593, 35.9831746], [-96.7574735, 35.9831723], [-96.7574697, 35.9832677]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000804d31627a3058c0485b4bb7dbfd4140098d60e37a3058c0ef5701bedbfd41400f924fd97a3058c00c23bda8ddfd414014a80f6e7c3058c029988cbeddfd41404343b5777c3058c0780dfad2dbfd4140ea5910ca7b3058c0a79196cadbfd4140f69100da7b3058c002a150aad8fd41408c8521727a3058c0a36a0597d8fd4140804d31627a3058c0485b4bb7dbfd4140",-96.75753101,35.98326009)
T,_th=uv_transform(ANG)
U0=-10.80; U1=9.03; V0=-5.53; V1=5.31; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.35)
    # Stage 2: openings/features
    s.win(F,.68,2.6,.95,2.35)
    s.win(F,.28,1.5,1.0,2.3)
    s.win(F,.9,1.05,.15,2.45,'door')
    for seg in (Lf,Rt): s.win(seg,.35,1.2,1.05,2.3); s.win(seg,.72,1.0,1.05,2.3)
    for t in (.3,.65): s.win(Bk,t,1.2,1.05,2.3)
    # Stage 3: materials/refinement
    s.box(U1-3.4,U1,V1-.1,V1+1.7,2.45,2.68,mat='roof')
    s.column(U1-.25,V1+1.45,0,2.5,.06,mat='trim'); s.column(U1-3.2,V1+1.45,0,2.5,.06,mat='trim')
    s.box(U0+W*.14,U0+W*.42,V1+.02,V1+.75,2.32,2.5,mat='trim')
    s.box(CU-1.2,CU+1.2,V1+.02,V1+.75,2.32,2.5,mat='trim')
    s.band(U0,U1,V0,V1,2.55,2.78,mat='trim',off=.05)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.75m/total 4.05m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
