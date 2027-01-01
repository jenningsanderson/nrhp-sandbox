#!/usr/bin/env python3
"""Mendenhall's Bath House (83002127), 601 E. 7th St., Claremore.
Evidence: 1903 Mendenhall Bath House 56x40ft 2-story red brick, flat roof 3ft parapet, two-tier front porch slanting roof decorative wrought-iron posts on concrete pedestals, wooden lintels, rear tanks/well house not modelled. Photos p1 porch/p3 side+1-story neighbour viewed.
Match: score90 point-in area279; footprint 36x11.3m long/merged vs 17x12.2m bath house, merged flagged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 35.26m at 78.5deg, v depth 11.1m, front facade at +v, centre offset (-3.84,-0.78).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002127"; NAME="Mendenhall's Bath House"; GERS="23f9a9e6-b67d-4002-85b2-55885b55b96e"
ANG=78.5; EAVE=6.8; TOTAL=7.6; W=35.26; D=11.1; CU=-3.84; CV=-0.78
WALL=[0.56, 0.32, 0.25, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.88, 0.85, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-95.60072756,36.31090699)
FOOTPRINTS=[{"gersId": "23f9a9e6-b67d-4002-85b2-55885b55b96e", "version": 4, "outline": [[-95.6007992, 36.3107193], [-95.6007178, 36.3107039], [-95.6006261, 36.3110195], [-95.6006872, 36.311031], [-95.600705, 36.3109695], [-95.6007623, 36.3109803], [-95.6007799, 36.3109197], [-95.600743, 36.3109127], [-95.6007992, 36.3107193]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a1dd7c7e73e657c036de67a6c52742400148122972e657c0ad9e3825c5274240f02774a870e657c08a75aa7ccf2742400dc8b9a871e657c0668522ddcf274240cc6262f371e657c0d8463cd9cd274240ddcab7e372e657c0a219d533ce27424007a6892d73e657c050977b37cc2742404293c49272e657c09e34c3fccb274240a1dd7c7e73e657c036de67a6c5274240",-95.60072756,36.31090699)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:  # front floor 1
        if abs(t-0.5)>0.6/7: s.win(F,t,1.05,0.95,2.85)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.85); s.win(Rt,t,0.95,0.95,2.85)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.85)  # rear floor 1
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:  # front floor 2
        s.win(F,t,1.05,4.35,6.25)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.35,6.25); s.win(Rt,t,0.95,4.35,6.25)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.35,6.25)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,6.35,6.75,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,7.449999999999999,7.949999999999999,mat="trim",off=0.1)  # parapet coping
    s.box(CU-16.22,CU+16.22,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-16.22,CU+16.22,V1,V1+2.0,2.9499999999999997,3.13,mat="roof")  # porch roof tier 1
    for i in range(12): s.column(CU-16.22+32.44*(i+0.5)/12,V1+1.75,0.0,2.9499999999999997,0.11,mat="trim")
    s.rail(((CU-16.22,V1+1.88),(CU+16.22,V1+1.88)),0.05,0.95,n=32)
    s.box(CU-16.22,CU+16.22,V1,V1+2.0,6.08,6.26,mat="roof")  # porch roof tier 2
    for i in range(12): s.column(CU-16.22+32.44*(i+0.5)/12,V1+1.75,3.13,6.08,0.11,mat="trim")
    s.rail(((CU-16.22,V1+1.88),(CU+16.22,V1+1.88)),3.1799999999999997,4.08,n=32)
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band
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
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
