#!/usr/bin/env python3
"""Meyer, Maurice, Barracks (82003698), College Hill, Claremore.
Evidence: 1920 Maurice Meyer Hall, 2-story red brick running bond, flat roof, rusticated foundation/white water table, 8x50ft front porch rusticated wall, 4 Ionic columns full entablature pediment, brick friezes, 5 windows SE of porch + 4 SW per floor. Photos p1/p3 viewed.
Match: REJECT nearest Taylor Center 3894m2 merged/new; choose named 'Meyer Hall' score1.2 dist38.8m area742 by name convergence, identity_held. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 47.98m at 78.1deg, v depth 31.74m, front facade at +v, centre offset (-0.69,4.96).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003698"; NAME='Meyer, Maurice, Barracks'; GERS="7a43d8ee-c69c-41dc-94ca-e9e5afbe63bf"
ANG=78.1; EAVE=7.6; TOTAL=8.6; W=47.98; D=31.74; CU=-0.69; CV=4.96
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-95.63489632,36.31947226)
FOOTPRINTS=[{"gersId": "7a43d8ee-c69c-41dc-94ca-e9e5afbe63bf", "version": 2, "outline": [[-95.6348022, 36.3196761], [-95.6349177, 36.3196855], [-95.634948, 36.3195185], [-95.63512, 36.3195388], [-95.635139, 36.3194492], [-95.6349518, 36.3194278], [-95.6349898, 36.3192556], [-95.6348804, 36.3192403], [-95.6348532, 36.3193797], [-95.634794, 36.3193734], [-95.6347695, 36.3195009], [-95.6347799, 36.3195012], [-95.6347749, 36.3195308], [-95.6348281, 36.3195338], [-95.6348022, 36.3196761]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000721b6899a0e857c00b687d25eb284240b349d97da2e857c0b1c05774eb28424047aaeffca2e857c0c6fb71fbe528424046425bcea5e857c0cbe6bba5e6284240815a0c1ea6e857c0df5d1db6e328424053e2df0ca3e857c074379902e3284240ca1242aca3e857c04d88145edd284240c5b766e1a1e857c05908bcdddc284240b3f0506fa1e857c0ce401b6fe12842409c6c0377a0e857c02e1b423ae1284240e4bf4010a0e857c07345ce67e52842401faadf3ba0e857c03184526ae528424096f4e626a0e857c04908a062e62842403c050a06a1e857c0ba7bca7be6284240721b6899a0e857c00b687d25eb284240",-95.63489632,36.31947226)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]:  # front floor 1
        if abs(t-0.5)>0.6/10: s.win(F,t,1.05,0.95,3.25)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,0.95,0.95,3.25); s.win(Rt,t,0.95,0.95,3.25)  # sides floor 1
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Bk,t,0.95,0.95,3.25)  # rear floor 1
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]:  # front floor 2
        s.win(F,t,1.05,4.75,7.05)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,0.95,4.75,7.05); s.win(Rt,t,0.95,4.75,7.05)  # sides floor 2
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Bk,t,0.95,4.75,7.05)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,7.1499999999999995,7.55,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,8.45,8.95,mat="trim",off=0.1)  # parapet coping
    s.box(CU-7.00,CU+7.00,V1,V1+2.4,0,0.35,mat="trim")  # portico platform
    for i in range(4): s.column(CU-7.00+14.00*(i+0.5)/4,V1+2.05,0.35,6.8999999999999995,0.17,mat="trim")
    s.box(CU-7.30,CU+7.30,V1-0.1,V1+2.5,6.8999999999999995,7.35,mat="trim")  # entablature
    s.roof_gable(CU-7.00,CU+7.00,V1,V1+2.4,7.35,8.6,axis="v",over=0.2)  # pediment
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
