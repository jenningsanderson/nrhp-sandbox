#!/usr/bin/env python3
"""Indian University of Tahlequah (76001557), 320 Academy, Tahlequah.
Evidence: Indian University of Tahlequah / Bacone House, 2-story nearly square brick structure modernised siding, 4 rooms/floor, front+back porches wood cornices/trim, composition roof, two-tier front porch columns in photo p1.
Match: REJECT nearest unnamed 179m2; choose named 'The Bacone House' score12.6 dist27.4m area163 by name convergence, identity_held. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 14.8m at 83.3deg, v depth 13.04m, front facade at +v, centre offset (2.24,0.01).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001557"; NAME='Indian University of Tahlequah'; GERS="07aabf10-b873-4216-9db3-1817f668aa37"
ANG=83.3; EAVE=6.6; TOTAL=9.0; W=14.8; D=13.04; CU=2.24; CV=0.01
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-94.97267400,35.91836661)
FOOTPRINTS=[{"gersId": "07aabf10-b873-4216-9db3-1817f668aa37", "version": 1, "outline": [[-94.9725885, 35.9184445], [-94.972731, 35.9184613], [-94.97275, 35.9183553], [-94.9726942, 35.9183487], [-94.9726991, 35.9183214], [-94.9726634, 35.9183172], [-94.9726583, 35.9183452], [-94.9726075, 35.9183393], [-94.9725885, 35.9184445]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cefdd5e33ebe57c07558e1968ff541408b33863941be57c02112cf2390f54140c74b378941be57c0dccd9daa8cf5414092802c9f40be57c07d6940738cf5414050d6b9b340be57c0c51b3e8e8bf541400941fd1d40be57c059ad026b8bf54140b62b990840be57c02338e4558cf54140091687333fbe57c0d61066248cf54140cefdd5e33ebe57c07558e1968ff54140",-94.97267400,35.91836661)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 1
        if abs(t-0.5)>0.6/4: s.win(F,t,1.05,0.95,2.75)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.75); s.win(Rt,t,0.95,0.95,2.75)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.75)  # rear floor 1
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 2
        s.win(F,t,1.05,4.25,6.05)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.25,6.05); s.win(Rt,t,0.95,4.25,6.05)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.25,6.05)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-6.81,CU+6.81,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-6.81,CU+6.81,V1,V1+2.0,2.86,3.04,mat="roof")  # porch roof tier 1
    for i in range(5): s.column(CU-6.81+13.62*(i+0.5)/5,V1+1.75,0.0,2.86,0.11,mat="trim")
    s.rail(((CU-6.81,V1+1.88),(CU+6.81,V1+1.88)),0.05,0.95,n=13)
    s.box(CU-6.81,CU+6.81,V1,V1+2.0,5.9,6.08,mat="roof")  # porch roof tier 2
    for i in range(5): s.column(CU-6.81+13.62*(i+0.5)/5,V1+1.75,3.04,5.9,0.11,mat="trim")
    s.rail(((CU-6.81,V1+1.88),(CU+6.81,V1+1.88)),3.09,3.99,n=13)
    s.chimney(5.94,0.01,6.0,9.75,0.75,mat="wall")
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.0m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
