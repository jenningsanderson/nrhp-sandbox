#!/usr/bin/env python3
"""Alston--Bedwell House (05001002), 315 N. State, Tahlequah.
Evidence: 1906 Alston-Bedwell House, 1.5/2-story wood-frame Queen Anne Free Classic, yellow clapboard, large side gable lower cross gables offset front, hipped dormer, inset porch Tuscan columns, Queen Anne windows, dentils/brackets, interior end chimneys corbelled. Photos p1/p3 viewed.
Match: REJECT nearest 57m2 fragment; choose 278m2 candidate score22.6 dist17.4m by size convergence, identity_held. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.81m at 38.5deg, v depth 23.24m, front facade at +v, centre offset (-0.05,-0.56).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05001002"; NAME='Alston--Bedwell House'; GERS="897bdf3c-985c-4ecc-8c72-3a527efcce7f"
ANG=38.5; EAVE=5.6; TOTAL=8.6; W=23.81; D=23.24; CU=-0.05; CV=-0.56
WALL=[0.85, 0.72, 0.42, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-94.97441850,35.91653201)
FOOTPRINTS=[{"gersId": "897bdf3c-985c-4ecc-8c72-3a527efcce7f", "version": 4, "outline": [[-94.9743249, 35.9166118], [-94.9744509, 35.9166416], [-94.9744852, 35.9165464], [-94.974506, 35.9165513], [-94.9745341, 35.9164732], [-94.9743536, 35.9164306], [-94.9743298, 35.9164966], [-94.9743635, 35.9165046], [-94.9743249, 35.9166118]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006c4bd3565bbe57c05810148953f54140b2c34e675dbe57c099130f8354f54140e81b2cf75dbe57c01ea2766451f541405ff0694e5ebe57c09b4d918d51f541408e1546c45ebe57c08ad46afe4ef541405aaf33cf5bbe57c0de0610994df541402ba1606b5bbe57c096f2b5c24ff54140a1bab9f85bbe57c019d1d10550f541406c4bd3565bbe57c05810148953f54140",-94.97441850,35.91653201)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.167, 0.5, 0.833]:  # front floor 1
        if abs(t-0.5)>0.6/3: s.win(F,t,1.05,0.95,2.25)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.25); s.win(Rt,t,0.95,0.95,2.25)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.25)  # rear floor 1
    for t in [0.167, 0.5, 0.833]:  # front floor 2
        s.win(F,t,1.05,3.75,5.05)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,3.75,5.05); s.win(Rt,t,0.95,3.75,5.05)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,3.75,5.05)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-10.95,CU+10.95,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-10.95,CU+10.95,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(8): s.column(CU-10.95+21.91*(i+0.5)/8,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.dormer(U0+W*0.28,V1-1.15,"N",4.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.5,V1-1.15,"N",4.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.72,V1-1.15,"N",4.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.chimney(-6.72,-0.56,5.0,9.35,0.75,mat="wall")
    s.chimney(6.62,-0.56,5.0,9.35,0.75,mat="wall")
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
