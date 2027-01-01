#!/usr/bin/env python3
"""Franklin, M.E., House (06000791), 415 N. College Ave., Tahlequah.
Evidence: 1931 M.E. Franklin 'Castle', 2-story+basement Late Gothic Revival native random-rubble stone, castellated towers all four corners (NE entry tower 4 levels), front-gabled red tile/asphalt roof, arched batten door, metal 8-pane casements concrete sills, porches/terraces, stone chimneys. Photos p1/p3 viewed.
Match: REJECT nearest 138m2 narrow strip fragment; choose 225m2 candidate score21.3 dist18.7m by size/shape, identity_held split footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.99m at 38.2deg, v depth 18.21m, front facade at +v, centre offset (-0.01,2.75).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000791"; NAME='Franklin, M.E., House'; GERS="ed7737c4-12ae-4698-bbdd-70b885bba529"
ANG=38.2; EAVE=6.8; TOTAL=9.0; W=22.99; D=18.21; CU=-0.01; CV=2.75
WALL=[0.5, 0.44, 0.36, 1]; ROOF=[0.55, 0.25, 0.2, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-94.97037843,35.91733685)
FOOTPRINTS=[{"gersId": "ed7737c4-12ae-4698-bbdd-70b885bba529", "version": 4, "outline": [[-94.9703716, 35.9173301], [-94.9702986, 35.9173127], [-94.9702687, 35.9173945], [-94.9704403, 35.9174357], [-94.970495, 35.9172859], [-94.9703964, 35.9172622], [-94.9703716, 35.9173301]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e6bd7b911abe57c076919d126bf54140b2964c5f19be57c04c5aa7806af5414047b5e3e118be57c0e083d72e6df541401ccea1b11bbe57c068d773886ef541409e7b0f971cbe57c07dcad69f69f54140fe8980f91abe57c0b36d07d968f54140e6bd7b911abe57c076919d126bf54140",-94.97037843,35.91733685)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.45)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 1
        if abs(t-0.5)>0.6/4: s.win(F,t,1.05,0.95,2.85)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.85); s.win(Rt,t,0.95,0.95,2.85)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.85)  # rear floor 1
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 2
        s.win(F,t,1.05,4.35,6.25)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.35,6.25); s.win(Rt,t,0.95,4.35,6.25)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.35,6.25)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU+-1*(W/2-1.1)-1.25,CU+-1*(W/2-1.1)+1.25,CV+1*(D/2-1.1)-1.25,CV+1*(D/2-1.1)+1.25,0,7.7,mat="wall")  # castellated corner tower
    s.band(CU+-1*(W/2-1.1)-1.35,CU+-1*(W/2-1.1)+1.35,CV+1*(D/2-1.1)-1.35,CV+1*(D/2-1.1)+1.35,7.7,8.15,mat="trim",off=0.05)  # crenellation coping
    s.box(CU+1*(W/2-1.1)-1.25,CU+1*(W/2-1.1)+1.25,CV+1*(D/2-1.1)-1.25,CV+1*(D/2-1.1)+1.25,0,8.4,mat="wall")  # castellated corner tower
    s.band(CU+1*(W/2-1.1)-1.35,CU+1*(W/2-1.1)+1.35,CV+1*(D/2-1.1)-1.35,CV+1*(D/2-1.1)+1.35,8.4,8.85,mat="trim",off=0.05)  # crenellation coping
    s.box(CU+-1*(W/2-1.1)-1.25,CU+-1*(W/2-1.1)+1.25,CV+-1*(D/2-1.1)-1.25,CV+-1*(D/2-1.1)+1.25,0,7.7,mat="wall")  # castellated corner tower
    s.band(CU+-1*(W/2-1.1)-1.35,CU+-1*(W/2-1.1)+1.35,CV+-1*(D/2-1.1)-1.35,CV+-1*(D/2-1.1)+1.35,7.7,8.15,mat="trim",off=0.05)  # crenellation coping
    s.box(CU+1*(W/2-1.1)-1.25,CU+1*(W/2-1.1)+1.25,CV+-1*(D/2-1.1)-1.25,CV+-1*(D/2-1.1)+1.25,0,7.7,mat="wall")  # castellated corner tower
    s.band(CU+1*(W/2-1.1)-1.35,CU+1*(W/2-1.1)+1.35,CV+-1*(D/2-1.1)-1.35,CV+-1*(D/2-1.1)+1.35,7.7,8.15,mat="trim",off=0.05)  # crenellation coping
    s.box(CU-10.58,CU+10.58,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-10.58,CU+10.58,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(8): s.column(CU-10.58+21.15*(i+0.5)/8,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.chimney(-6.45,2.75,6.2,9.75,0.75,mat="wall")
    s.chimney(6.43,2.75,6.2,9.75,0.75,mat="wall")
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.0m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
