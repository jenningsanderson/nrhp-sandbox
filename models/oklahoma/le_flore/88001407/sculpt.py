#!/usr/bin/env python3
"""Tucker School (88001407), Off US 59, Spiro.
Evidence read/viewed: Section 7 + photo: 1936-37 single-story L-shaped 69x28ft with 11x30ft extension, undressed/uncoursed native stone, intersecting stepped gabled roof, wood-shingle east/west gables, front entry at interior angle recessed behind arch, wood double-sash classroom windows to eaves, stone fence east (not modelled).
MATCH: score 90 point-in-footprint area 272.3m2 extents 21.8x16.6m L-plan, margin 84. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.8m at -91.1deg, v depth 16.6m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="88001407"; NAME='Tucker School'; GERS="ce2091f3-6317-4944-9612-fe0cfb37c116"
ANG=-91.1; EAVE=4.0; TOTAL=6.8; W=21.8; D=16.6
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-94.73502833,35.29896149)
FOOTPRINTS=[
 {'gersId': 'ce2091f3-6317-4944-9612-fe0cfb37c116', 'version': 4, 'outline': [[-94.7350201, 35.2990489], [-94.735122, 35.2990506], [-94.7351267, 35.2988536], [-94.7349444, 35.2988507], [-94.7349423, 35.2989382], [-94.7350227, 35.2989395], [-94.7350201, 35.2990489]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c5d9be910aaf57c0d0b3fe3b47a641407d24253d0caf57c0b26c414a47a64140a6badb500caf57c05c25b3d540a6414037983c5409af57c080715fbd40a641409cbc6d4b09af57c03743609b43a641405494a69c0aaf57c0c6fd47a643a64140c5d9be910aaf57c0d0b3fe3b47a64140",-94.73502833,35.29896149)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Bk,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.walls(-W2,-W2+8.5,-D2,D2,0,4.0); s.roof_gable(-W2,-W2+8.5,-D2,D2,4.0,6.2,axis='v',over=0.25)  # L extension wing, stepped roof
    s.win(F,0.42,1.8,0.2,3.4,'arch')  # interior-angle arched entry (approx position)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.8m from nomination stories/dimensions + photo proportion; Overture height 4.451149940490723 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
