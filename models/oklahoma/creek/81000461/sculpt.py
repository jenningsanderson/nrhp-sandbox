#!/usr/bin/env python3
"""Tidal School (81000461), S of Drumright off OK 16, Drumright.
Evidence: c.1915 Tidal School, 35x118ft two-story red brick Georgian Revival, gabled composition roof, false-end chimneys E/W, projecting pedimented end bays front, twelve 9/9 second-floor + 6/6 first-floor front sash, arched west entrance double doors, wooden central belfry, south center double doors + eight 6/6.
MATCH: GERS e42455ee-75cc-4dea-86ae-ffde6bebbdf5 v4 score 31.1 dist 8.9m area 425.2m2 sources ['Microsoft ML Buildings']; identity_held: assumptive nearest 8.9m, score31.1; 36.5x11.8m vs 118x35ft good. Anchor=footprint ring vertex-mean, never NRHP point [-96.58468210699999, 35.96287058200005].
Frame: ANG 0 (u=east width 36.5m, v=north depth 11.8m), front N. Bbox centre offset (3.64,-1.18)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000461"; NAME="Tidal School"; GERS="e42455ee-75cc-4dea-86ae-ffde6bebbdf5"
ANG=0.0; EAVE=6.8; TOTAL=9.4; W=36.5; D=11.8; CX=3.645; CY=-1.181
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.4, 0.37, 0.35, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-96.58448050,35.96300678)
FOOTPRINTS=[{'gersId': 'e42455ee-75cc-4dea-86ae-ffde6bebbdf5', 'version': 4, 'outline': [[-96.5846423, 35.9630495], [-96.5846428, 35.9629441], [-96.5842378, 35.9629427], [-96.5842373, 35.9630481], [-96.5846423, 35.9630495]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ed9689c76a2558c0ee76bd3445fb4140e175a2c96a2558c026b094c041fb41409105f126642558c00236d6b441fb41409d26d824642558c0cbfcfe2845fb4140ed9689c76a2558c0ee76bd3445fb4140",-96.58448050,35.96300678)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((-W2,D2),(W2,D2)); Bk=((-W2,-D2),(W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/bay rhythm (8 bays x 2 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(2):
            for i in range(8): s.win(F,(i+0.5)/8,1.15,0.55+fl*3.40,2.85+fl*3.40)
    for fl in range(2):
            for i in range(8): s.win(Bk,(i+0.5)/8,1.05,0.6+fl*3.40,2.80+fl*3.40)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    for t in [i/13 for i in range(1,13)]: s.win(F,t,0.95,4.1,6.3)
    s.box(-1.1,1.1,-1.1,1.1,9.0,11.0,mat='trim'); s.pyramid(0,0,1.35,1.35,11.0,12.4)  # wooden belfry
    for u in (-W2+0.5,W2-0.5): s.chimney(u,0,8.2,10.2,0.9)
    s.win(F,0.06,1.7,0.9,3.4,'arch')
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; entry steps at central door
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
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form/story count + photo proportion; Overture height 4.808631896972656 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
