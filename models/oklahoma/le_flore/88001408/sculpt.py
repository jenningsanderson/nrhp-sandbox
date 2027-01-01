#!/usr/bin/env python3
"""Williams School (88001408), NW of Cameron, Cameron.
Evidence read/viewed: Section 7 + photo: 1936-37 single-story rectangular 72x40ft untooled native sandstone, hipped composition-shingle roof, blind gable dormer above frontal entry archway, end entries recessed behind arches, window openings to eaves partly enclosed with wood inserts, two chimneys in photo.
MATCH: nearest candidate score 2.5 dist 37.5m area 327.4m2 extents 23.7x14.1m vs nomination 21.9x12.2m; no closer plausible footprint, size-convergence identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.7m at 89.5deg, v depth 14.1m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="88001408"; NAME='Williams School'; GERS="7c12ae3e-2f0f-4e5f-871a-efc33485eea0"
ANG=89.5; EAVE=4.2; TOTAL=6.6; W=23.7; D=14.1
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.38, 0.28, 0.2, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-94.55048143,35.16681532)
FOOTPRINTS=[
 {'gersId': '7c12ae3e-2f0f-4e5f-871a-efc33485eea0', 'version': 4, 'outline': [[-94.5505138, 35.1667263], [-94.5503647, 35.1667252], [-94.5503623, 35.1669392], [-94.5505167, 35.1669403], [-94.5505178, 35.166846], [-94.5505151, 35.166846], [-94.5505157, 35.1667943], [-94.550513, 35.1667943], [-94.5505138, 35.1667263]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cabf3b9e3ba357c009f1924957954140ddd7dc2c39a357c0a4b5584057954140e3dccb2239a357c0d03582435e954140b89965aa3ba357c03571bc4c5e9541406ab702af3ba357c0f5bbb0355b954140119dafa33ba357c0f5bbb0355b954140d0db33a63ba357c061d4ff835995414076c1e09a3ba357c061d4ff8359954140cabf3b9e3ba357c009f1924957954140",-94.55048143,35.16681532)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=6.0,over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-1.1,1.1,-D2-0.5,-D2,4.0,5.7,mat='wall'); s.roof_gable(-1.3,1.3,-D2-0.6,-D2+0.8,5.7,6.5,axis='v',over=0.1)  # blind dormer
    for t in (0.2,0.8): s.win(F,t,5.0,1.2,3.9)
    s.win(F,0.5,1.8,0.2,3.5,'arch'); s.chimney(-4,0,5.4,7.0,0.7); s.chimney(4,0,5.4,7.0,0.7)
    # Stage 5 judge fix: dormer/gable window centred on front; entry steps at central door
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.6m from nomination stories/dimensions + photo proportion; Overture height 4.303136348724365 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
