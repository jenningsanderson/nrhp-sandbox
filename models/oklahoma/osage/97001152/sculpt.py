#!/usr/bin/env python3
"""Wolverine Oil Company Drayage Barn (97001152), OK 11, 3.5 mi. N of Avant, Avant.
Evidence read/viewed: Section 7 + photo: Wolverine Oil Drayage Barn 1923, 40x80ft 40ft high masonry English gambrel roof, 16in thick 14ft high rough-cut ashlar random walls, galvanized metal roof over green shingles 2ft overhang exposed rafter tails, wood drop-siding gables (masonite covered), two hayloft doors west gable + third above, three east gable doors, 8ft ground door west with 9.5ft entry cover, original windows partly boarded.
MATCH: score 34.3 dist 5.7m area 226.2m2 extents 22.7x10.0m vs nomination 24.4x12.2m, margin 34.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.7m at -136.9deg, v depth 11.0m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="97001152"; NAME='Wolverine Oil Company Drayage Barn'; GERS="c4aa0ede-bc57-44ca-a41d-b40770608128"
ANG=-136.9; EAVE=4.3; TOTAL=12.2; W=22.7; D=11.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.07207102,36.54344500)
FOOTPRINTS=[
 {'gersId': 'c4aa0ede-bc57-44ca-a41d-b40770608128', 'version': 1, 'outline': [[-96.0720277, 36.5435272], [-96.0722128, 36.5433872], [-96.072136, 36.5433217], [-96.0719509, 36.5434617], [-96.0720277, 36.5435272]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fef9111a9c0458c0443e9e4c9245424091966f229f0458c0528836b68d454240503750e09d0458c0835ac2908b454240bd9af2d79a0458c075102a2790454240fef9111a9c0458c0443e9e4c92454240",-96.07207102,36.54344500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    for v in (-2.2,2.2): s.win(((-W2,-D2),(-W2,D2)),0.5+v/22,1.4,6.0,8.6,'door')  # west hayloft doors approx
    s.win(((-W2,-D2),(-W2,D2)),0.5,2.4,0.2,3.6,'door')  # 8ft ground door
    s.box(-W2-1.2,-W2,-2.9,2.9,3.7,3.95,mat='roof')  # entry rain cover
    # Stage 5 judge fix: hayloft door in front gable and entry cover; entry steps at central door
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
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 12.2m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
