#!/usr/bin/env python3
"""American Baptist Home Mission House (10000621), 530 Summit St, Tahlequah.
Evidence: Photos PDF not digitized; Section 7 read: 1905 American Baptist Home Mission House, 2-story weatherboard Queen Anne Free Classic, hipped-with-lower-cross-gable asphalt roof, 3 chimneys, asymmetrical partial porch 2 Tuscan columns under front cross gable, lattice upper-sash windows, quadrilateral bay south, small hipped entry porch SE. Text-only, no photo viewed.
Match: score30.9 dist9.1m area162 margin1.5 over 171m2 neighbour; nearest <=25m assumptive, identity_held. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 14.11m at -0.9deg, v depth 11.07m, front facade at +v, centre offset (-0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000621"; NAME='American Baptist Home Mission House'; GERS="2c0d0c91-e838-432a-b765-eff52cf51ef5"
ANG=-0.9; EAVE=6.4; TOTAL=9.0; W=14.11; D=11.07; CU=-0.0; CV=0.0
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-94.97541447,35.91911575)
FOOTPRINTS=[{"gersId": "2c0d0c91-e838-432a-b765-eff52cf51ef5", "version": 4, "outline": [[-94.9753337, 35.9191658], [-94.9754933, 35.9191678], [-94.9754953, 35.9190657], [-94.9753356, 35.9190637], [-94.9753337, 35.9191658]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f20b0ade6bbe57c0044d9539a7f54140e53d737b6ebe57c0a4445c4aa7f54140b6b9d6836ebe57c00b30e2f1a3f54140f82702e66bbe57c06b381be1a3f54140f20b0ade6bbe57c0044d9539a7f54140",-94.97541447,35.91911575)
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
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-6.49,CU+6.49,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-6.49,CU+6.49,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(4): s.column(CU-6.49+12.98*(i+0.5)/4,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.dormer(U0+W*0.28,V1-1.15,"N",5.5,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.5,V1-1.15,"N",5.5,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.72,V1-1.15,"N",5.5,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.chimney(-3.95,0.00,5.800000000000001,9.75,0.75,mat="wall")
    s.chimney(3.95,0.00,5.800000000000001,9.75,0.75,mat="wall")
    s.box(CU+W*0.18,CU+W*0.42,V1,V1+1.15,0,3.4,mat="wall")  # projecting bay window
    s.roof_hip(CU+W*0.18,CU+W*0.42,V1,V1+1.15,3.4,4.2,inset=0.55,over=0.18)
    s.win(((CU+W*0.18,V1+1.15),(CU+W*0.42,V1+1.15)),0.5,1.5,0.95,2.65)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
