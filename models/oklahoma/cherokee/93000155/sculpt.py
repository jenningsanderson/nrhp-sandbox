#!/usr/bin/env python3
"""Thompson, Joseph M., House (93000155), 300 S. College Ave., Tahlequah.
Evidence: Joseph M. Thompson House, asymmetrical clapboard cross-gabled steep roof, sandstone foundation, brick chimneys, NE/NW porches, east bay + north oriel hipped roofs brackets, jerkinhead gables wide eaves scroll brackets, fish-scale/diamond shingles, Eastlake entry porch. Photos p1/p3 viewed.
Match: REJECT near houses at offset NRHP point; choose named 'Thompson House' score18.9 dist272m area218 at 300 S College geography by name/address convergence, identity_held point offset. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 19.95m at -9.1deg, v depth 15.22m, front facade at +v, centre offset (-0.2,1.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000155"; NAME='Thompson, Joseph M., House'; GERS="540c329c-330d-4fda-b9c6-c1b7b034284b"
ANG=-9.1; EAVE=6.6; TOTAL=9.6; W=19.95; D=15.22; CU=-0.2; CV=1.0
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.55, 0.35, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-94.97393404,35.91149018)
FOOTPRINTS=[{"gersId": "540c329c-330d-4fda-b9c6-c1b7b034284b", "version": 2, "outline": [[-94.9738419, 35.9115407], [-94.973958, 35.9115736], [-94.9739735, 35.9115357], [-94.9740211, 35.9115508], [-94.9740539, 35.9114736], [-94.9739982, 35.9114599], [-94.9740032, 35.91145], [-94.9739191, 35.9114262], [-94.973911, 35.9114452], [-94.9738498, 35.9114279], [-94.9738212, 35.9114941], [-94.9738576, 35.9115044], [-94.9738419, 35.9115407]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005efef96c53be57c08abc9b5dadf441405d6bef5355be57c0d0f29771aef44140ec6af29455be57c07851aa33adf441404b87985c56be57c0425255b2adf44140a4422be656be57c06d95bb2aabf4414039d78bfc55be57c0c60ecfb7aaf44140c28c841156be57c038f8c264aaf44140c9dcc6b054be57c0d9db1c9da9f44140bd8dcd8e54be57c0500c7f3caaf44140d58d1c8e53be57c0bb945faba9f44140b289271653be57c09cffb2d6abf4414082bdd3ae53be57c07e141a2dacf441405efef96c53be57c08abc9b5dadf44140",-94.97393404,35.91149018)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="v",over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.167, 0.5, 0.833]:  # front floor 1
        if abs(t-0.5)>0.6/3: s.win(F,t,1.05,0.95,2.75)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,2.75); s.win(Rt,t,0.95,0.95,2.75)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,2.75)  # rear floor 1
    for t in [0.167, 0.5, 0.833]:  # front floor 2
        s.win(F,t,1.05,4.25,6.05)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,4.25,6.05); s.win(Rt,t,0.95,4.25,6.05)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,4.25,6.05)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.box(CU-9.18,CU+9.18,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-9.18,CU+9.18,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(7): s.column(CU-9.18+18.35*(i+0.5)/7,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.box(CU+W*0.18,CU+W*0.42,V1,V1+1.15,0,3.4,mat="wall")  # projecting bay window
    s.roof_hip(CU+W*0.18,CU+W*0.42,V1,V1+1.15,3.4,4.2,inset=0.55,over=0.18)
    s.win(((CU+W*0.18,V1+1.15),(CU+W*0.42,V1+1.15)),0.5,1.5,0.95,2.65)
    s.chimney(-5.79,1.00,6.0,10.35,0.75,mat="wall")
    s.chimney(5.39,1.00,6.0,10.35,0.75,mat="wall")
    s.dormer(U0+W*0.28,V1-1.15,"N",5.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.5,V1-1.15,"N",5.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
    s.dormer(U0+W*0.72,V1-1.15,"N",5.699999999999999,w=1.15,h=1.35,depth=1.25)  # front dormer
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
