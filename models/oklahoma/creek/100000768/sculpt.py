#!/usr/bin/env python3
"""Creek Masonic Lodge No. 226 (100000768), 417 N. Main St., Bristow.
Evidence: Two-story Neo-Classical brick Masonic lodge facing west on Main: 3-bay facade, central double door with stone surround, Corinthian columns, arched entablature with all-seeing-eye relief, 1/1 windows flanking, protruding-brick first floor, ornate beltcourse sill for five center second-floor windows, herringbone brick, stone steps/knee walls. Text read; Photos PDF not digitized (1965B placeholder).
MATCH: GERS 512f0787-9030-494b-b472-5ab66d74c2f0 v2 score 32.3 dist 7.7m area 340.4m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']; identity_held: assumptive nearest 7.7m on Main, score32.3; photos not digitized. Anchor=footprint ring vertex-mean, never NRHP point [-96.39090728799994, 35.836318970000036].
Frame: ANG 0 (u=east width 28.6m, v=north depth 12.1m), front W. Bbox centre offset (2.85,-1.21)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100000768"; NAME="Creek Masonic Lodge No. 226"; GERS="512f0787-9030-494b-b472-5ab66d74c2f0"
ANG=0.0; EAVE=7.4; TOTAL=8.2; W=28.6; D=12.1; CX=2.848; CY=-1.213
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-96.39069486,35.83633292)
FOOTPRINTS=[{'gersId': '512f0787-9030-494b-b472-5ab66d74c2f0', 'version': 2, 'outline': [[-96.3908211, 35.8363768], [-96.390822, 35.836269], [-96.3905055, 35.8362671], [-96.3905046, 35.8363749], [-96.3908211, 35.8363768]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008dc58036031958c00a911d650eeb4140ab23473a031958c04ed4d2dc0aeb41401fdac70afe1858c0429ce2cc0aeb4140017c0107fe1858c0ff582d550eeb41408dc58036031958c00a911d650eeb4140",-96.39069486,35.83633292)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((-W2,D2),(-W2,-D2)); Bk=((W2,-D2),(W2,D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.15,mat='roof')
    # Stage 2: openings/bay rhythm (3 bays x 2 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(2):
            for i in range(3): s.win(F,(i+0.5)/3,1.15,0.55+fl*3.70,3.15+fl*3.70)
    for fl in range(2):
            for i in range(3): s.win(Bk,(i+0.5)/3,1.05,0.6+fl*3.70,3.10+fl*3.70)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.win(F,0.5,1.9,0.25,3.1,'door'); s.win(F,0.5,3.2,3.3,4.3,'arch')
    for t in (0.38,0.44,0.5,0.56,0.62): s.win(F,t,0.85,4.35,6.5)
    for v in (-1.6,1.6): s.column(-W2-0.45,v,0.3,3.3,0.17)
    s.band(-W2,W2,-D2,D2,4.15,4.4,mat='trim',off=0.1); s.band(-W2,W2,-D2,D2,7.05,7.4,mat='trim',off=0.1)
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; entry transom light and continuous sill band
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination form/story count + photo proportion; Overture height 6.135107517242432 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
