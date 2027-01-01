#!/usr/bin/env python3
"""Santa Fe Depot (81000460), Broadway and Harley Sts., Drumright.
Evidence: 1916 Santa Fe Depot, 24x104ft, 13ft ceilings, wood clapboard, composition shingles, west front bay ticket window with gabled dormer, freight doors, east four single + double 6/9 windows + two freight doors, south three 6/9 + Drumright plate, scrolled eave brackets, two corbelled interior chimneys, 1965 24x25 tin addition north. OSM footprint 10x33m chosen over ML 14x32 by width.
MATCH: GERS c961217e-b535-4b1a-a76a-6104efd9e7d4 v1 score 23.9 dist 16.1m area 321.1m2 sources ['OpenStreetMap']; identity_held: assumptive 16.1m, score23.9; length short vs 104+25ft. Anchor=footprint ring vertex-mean, never NRHP point [-96.59831753599997, 35.98892317200006].
Frame: ANG 0 (u=east width 10.0m, v=north depth 33.0m), front W. Bbox centre offset (0.54,-5.71)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000460"; NAME="Santa Fe Depot"; GERS="c961217e-b535-4b1a-a76a-6104efd9e7d4"
ANG=0.0; EAVE=4.6; TOTAL=6.8; W=10.0; D=33.0; CX=0.545; CY=-5.714
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-96.59808980,35.98906699)
FOOTPRINTS=[{'gersId': 'c961217e-b535-4b1a-a76a-6104efd9e7d4', 'version': 1, 'outline': [[-96.598139, 35.9888674], [-96.5980288, 35.9888662], [-96.5980285, 35.9891441], [-96.5980381, 35.9891448], [-96.5980393, 35.9891619], [-96.5980844, 35.9891644], [-96.5981317, 35.9891615], [-96.5981311, 35.989146], [-96.5981381, 35.9891462], [-96.598139, 35.9888674]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000094ddcce8472658c04f8afb3493fe41403b84961a462658c0558fea2a93fe4140dc645419462658c003441c469cfe4140c4509841462658c01581fb4b9cfe414041cea046462658c080796ddb9cfe4140dc8fca03472658c0092f66f09cfe4140db8c2eca472658c02d7b12d89cfe41401d4eaac7472658c00f7c0c569cfe4140767f06e5472658c039fbb9579cfe414094ddcce8472658c04f8afb3493fe4140",-96.59808980,35.98906699)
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
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings/bay rhythm (6 bays x 1 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(1):
            for i in range(6): s.win(F,(i+0.5)/6,1.15,0.55+fl*4.60,4.05+fl*4.60)
    for fl in range(1):
            for i in range(6): s.win(Bk,(i+0.5)/6,1.05,0.6+fl*4.60,4.00+fl*4.60)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.box(-W2-1.1,-W2,-1.6,1.6,0,3.4,mat='wall'); s.dormer(-W2-0.4,0,'W',4.4,w=2.4,h=1.5,depth=1.6)  # ticket bay+dormer
    for v in (-11,9): s.win(F,0.5 if False else (v+D2)/D,2.6,0.15,3.4,'door')
    for u,v in ((0,-8),(0,7)): s.chimney(u,v,5.6,7.4,0.65)
    s.brackets(F,4.55,n=10)
    s.box(-3.2,3.2,-D2-0.12,-D2+0.05,3.7,4.25,mat='accent')  # Drumright plate (lettering not modelled)
    # Stage 5 judge fix: entry steps at central door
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
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.8m from nomination form/story count + photo proportion; Overture height None noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
