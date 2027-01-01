#!/usr/bin/env python3
"""Belvidere, The (82003696), 109 N. Chickasaw Ave., Claremore.
Evidence: 1902 Belvidere, 3-story 42x42ft red/yellow brick Victorian Gothic, round front turrets conical roofs + square rear turrets pyramidal, hip roof, 3-tier front porch between turrets 4 Doric columns/floor balustraded decks, porte-cochere NE, stone lintels, 2 interior chimneys. Photos p1/p3 viewed.
Match: score90 point-in area366; footprint 21.9x21.5m oversize vs 12.8x12.8m house (turrets/porch/porte-cochere/ML), identity confident, footprint oversize flagged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 21.48m at -14.3deg, v depth 21.11m, front facade at +v, centre offset (-0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003696"; NAME='Belvidere, The'; GERS="eaf7ed74-c653-40b8-80b6-bb43854256ef"
ANG=-14.3; EAVE=9.6; TOTAL=12.4; W=21.48; D=21.11; CU=-0.0; CV=-0.0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.61027495,36.31109438)
FOOTPRINTS=[{"gersId": "eaf7ed74-c653-40b8-80b6-bb43854256ef", "version": 4, "outline": [[-95.6101346, 36.3111401], [-95.6103333, 36.3112069], [-95.6104153, 36.3110487], [-95.6102166, 36.3109818], [-95.6101346, 36.3111401]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001d4afe710ce757c0b2fc5470d327424039ca66b30fe757c010e5b0a0d5274240989e550b11e757c04efb9c71d02742407c1eedc90de757c05b536a40ce2742401d4afe710ce757c0b2fc5470d3274240",-95.61027495,36.31109438)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.167, 0.5, 0.833]:  # front floor 1
        if abs(t-0.5)>0.6/3: s.win(F,t,1.05,0.95,2.65)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.65); s.win(Rt,t,0.95,0.95,2.65)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.65)  # rear floor 1
    for t in [0.167, 0.5, 0.833]:  # front floor 2
        s.win(F,t,1.05,4.15,5.85)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.15,5.85); s.win(Rt,t,0.95,4.15,5.85)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.15,5.85)  # rear floor 2
    for t in [0.167, 0.5, 0.833]:  # front floor 3
        s.win(F,t,1.05,7.35,9.05)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,7.35,9.05); s.win(Rt,t,0.95,7.35,9.05)  # sides floor 3
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,7.35,9.05)  # rear floor 3
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,9.15,9.549999999999999,mat="trim",off=0.08)  # cornice/string band
    s.cyl(CU+-1*(W/2-0.4),CV+1*(D/2-0.4),1.55,0,10.299999999999999,mat="wall",seg=12)  # corner turret
    s.cone(CU+-1*(W/2-0.4),CV+1*(D/2-0.4),1.85,10.299999999999999,13.200000000000001,mat="roof",seg=12)  # conical turret roof+finial mass
    s.cyl(CU+1*(W/2-0.4),CV+1*(D/2-0.4),1.55,0,10.299999999999999,mat="wall",seg=12)  # corner turret
    s.cone(CU+1*(W/2-0.4),CV+1*(D/2-0.4),1.85,10.299999999999999,13.200000000000001,mat="roof",seg=12)  # conical turret roof+finial mass
    s.cyl(CU+-1*(W/2-0.4),CV+-1*(D/2-0.4),1.55,0,10.299999999999999,mat="wall",seg=12)  # corner turret
    s.cone(CU+-1*(W/2-0.4),CV+-1*(D/2-0.4),1.85,10.299999999999999,13.200000000000001,mat="roof",seg=12)  # conical turret roof+finial mass
    s.cyl(CU+1*(W/2-0.4),CV+-1*(D/2-0.4),1.55,0,10.299999999999999,mat="wall",seg=12)  # corner turret
    s.cone(CU+1*(W/2-0.4),CV+-1*(D/2-0.4),1.85,10.299999999999999,13.200000000000001,mat="roof",seg=12)  # conical turret roof+finial mass
    s.box(CU-9.88,CU+9.88,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-9.88,CU+9.88,V1,V1+2.0,2.76,2.94,mat="roof")  # porch roof tier 1
    for i in range(7): s.column(CU-9.88+19.76*(i+0.5)/7,V1+1.75,0.0,2.76,0.11,mat="trim")
    s.rail(((CU-9.88,V1+1.88),(CU+9.88,V1+1.88)),0.05,0.95,n=19)
    s.box(CU-9.88,CU+9.88,V1,V1+2.0,5.7,5.88,mat="roof")  # porch roof tier 2
    for i in range(7): s.column(CU-9.88+19.76*(i+0.5)/7,V1+1.75,2.94,5.7,0.11,mat="trim")
    s.rail(((CU-9.88,V1+1.88),(CU+9.88,V1+1.88)),2.9899999999999998,3.8899999999999997,n=19)
    s.box(CU-9.88,CU+9.88,V1,V1+2.0,8.65,8.83,mat="roof")  # porch roof tier 3
    for i in range(7): s.column(CU-9.88+19.76*(i+0.5)/7,V1+1.75,5.89,8.65,0.11,mat="trim")
    s.rail(((CU-9.88,V1+1.88),(CU+9.88,V1+1.88)),5.9399999999999995,6.84,n=19)
    s.chimney(-6.01,-0.00,9.0,13.15,0.75,mat="wall")
    s.chimney(6.01,-0.00,9.0,13.15,0.75,mat="wall")
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; entry transom light and continuous sill band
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 12.4m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
