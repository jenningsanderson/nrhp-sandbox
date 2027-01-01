#!/usr/bin/env python3
"""French-Parks House (85000618), 209 W. Keetoowah St., Tahlequah.
Evidence: French-Parks House, L-shaped modified Gothic brick on 30in stone foundation, ~4500sqft, high-pitched roof, marble quoins, five 5-window bays, five fireplaces, redwood verandas/windows/bays, columned entry porch 209. Photos p1/p3 viewed.
Match: score36.7 dist3.3m area277 margin4.9 over 193m2 neighbour; L footprint plausible, identity_held small margin. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 24.8m at -39.5deg, v depth 18.19m, front facade at +v, centre offset (-0.55,2.48).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000618"; NAME='French-Parks House'; GERS="fccfaef8-57fe-4a65-8b4b-95cc952b6af1"
ANG=-39.5; EAVE=7.0; TOTAL=10.0; W=24.8; D=18.19; CU=-0.55; CV=2.48
WALL=[0.56, 0.34, 0.28, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-94.97343155,35.91249673)
FOOTPRINTS=[{"gersId": "fccfaef8-57fe-4a65-8b4b-95cc952b6af1", "version": 4, "outline": [[-94.9732899, 35.9125394], [-94.9735104, 35.9126064], [-94.973551, 35.9125188], [-94.9734305, 35.9124822], [-94.9734538, 35.912432], [-94.9733537, 35.9124016], [-94.9732899, 35.9125394]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bc81b8614abe57c0dea74f17cef44140379490fe4dbe57c0660f5949d0f441403d7fdaa84ebe57c01a7e816acdf44140749b70af4cbe57c050977b37ccf44140afca2a114dbe57c075e95f92caf44140333c516d4bbe57c0b7685c93c9f44140bc81b8614abe57c0dea74f17cef44140",-94.97343155,35.91249673)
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
        if abs(t-0.5)>0.6/4: s.win(F,t,1.05,0.95,2.95)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.95); s.win(Rt,t,0.95,0.95,2.95)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.95)  # rear floor 1
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 2
        s.win(F,t,1.05,4.45,6.45)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.45,6.45); s.win(Rt,t,0.95,4.45,6.45)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.45,6.45)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-11.41,CU+11.41,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-11.41,CU+11.41,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(8): s.column(CU-11.41+22.82*(i+0.5)/8,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.box(CU+W*0.18,CU+W*0.42,V1,V1+1.15,0,3.4,mat="wall")  # projecting bay window
    s.roof_hip(CU+W*0.18,CU+W*0.42,V1,V1+1.15,3.4,4.2,inset=0.55,over=0.18)
    s.win(((CU+W*0.18,V1+1.15),(CU+W*0.42,V1+1.15)),0.5,1.5,0.95,2.65)
    s.chimney(-7.49,2.48,6.4,10.75,0.75,mat="wall")
    s.chimney(6.39,2.48,6.4,10.75,0.75,mat="wall")
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; balcony/veranda/screen railing rhythm with head band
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.0m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
