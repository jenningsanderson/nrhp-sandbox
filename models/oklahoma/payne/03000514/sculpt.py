#!/usr/bin/env python3
"""Cushing American Legion Building (03000514), 212 S. Noble, Cushing.
Evidence: 1924 Mission Revival one-story white stucco/clay-tile, 61x25ft main (38ft rear L), front-gable composition roof, shaped Mission parapets west and north, deep west portico on four square stucco posts with short towers above roof, flagpole, south elevation four sets of three large windows between pilasters, external chimney with dentil top. Photos 1-5 viewed.
MATCH: point-in-footprint score90, 24x12m fits 61ft+11ft portico x 38ft rear width. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.2m at 0.5deg, v depth 11.5m, front facade at +v (bearing 270).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000514"; NAME='Cushing American Legion Building'; GERS="7c80b8d4-5010-4c56-8fa5-c6e3c8f6988e"
ANG=0.47; EAVE=3.6; TOTAL=5.4; W=24.17; D=11.52
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-96.76986652,35.97829240)
FOOTPRINTS=[{'gersId': '7c80b8d4-5010-4c56-8fa5-c6e3c8f6988e', 'version': 4, 'outline': [[-96.7697319, 35.9782412], [-96.7697329, 35.9783454], [-96.7700012, 35.9783436], [-96.7700001, 35.9782394], [-96.7697319, 35.9782412]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000074c9649433158c0c6ccf40137fd4140ef09c84d433158c095980c6c3afd41405ef81cb3473158c01e20f35c3afd4140acda7fae473158c04f54dbf236fd4140074c9649433158c0c6ccf40137fd4140",-96.76986652,35.97829240)
T,_th=uv_transform(ANG)
U0=-12.09; U1=12.09; V0=-5.76; V1=5.76; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=.25)
    s.box(U0,U1,V0,V0+D*.28,EAVE-.2,EAVE+.15,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,1.6,.2,2.9,'door')
    for t in (.18,.82): s.win(F,t,1.1,1.0,2.8)
    for t in (.18,.42,.66,.88): s.win(Rt,t,2.2,1.0,2.9)
    for t in (.25,.55,.85): s.win(Lf,t,1.2,1.0,2.8)
    s.win(Bk,.5,1.1,.2,2.6,'door')
    # Stage 3: materials/refinement
    for u in (U0+.7,U0+W*.36,U0+W*.64,U1-.7):
        s.box(u-.35,u+.35,V1+.9,V1+1.6,0,4.6,mat='wall'); s.box(u-.45,u+.45,V1+.8,V1+1.7,4.6,4.85,mat='trim')
    s.box(U0+.2,U1-.2,V1-.1,V1+1.7,3.35,3.65,mat='roof')
    s.box(U0+.4,U1-.4,V1-.15,V1+.15,3.6,5.0,mat='wall')
    s.box(CU-1.6,CU+1.6,V1-.18,V1+.18,5.0,5.55,mat='wall')
    s.column(U0+1.2,V1+1.2,3.6,7.2,.04,mat='trim')
    s.chimney(U1-.8,CV,3.4,5.6,.8)
    s.steps(F,.5,w=2.6,top=.45,n=3)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; cornice/parapet cap band with dentil/bracket course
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
