#!/usr/bin/env python3
"""Bizzell Library, University of Oklahoma (01000071), 401 W. Brooks St., Norman.
Evidence: Bizzell Library OU: Collegiate Gothic red brick/stone, rectangular, low tiled mansard roof crenelated molding, south facade 13 bays, central battlement Tudor-arch entry angular turret towers gargoyles/niches, perpendicular tracery windows, side elevations four bays corner turrets two-story bay windows shaped parapet gables. Boundary includes additions. Photos viewed.
MATCH: Named 'Bizzell Memorial Library' 5771m2 dist 20.7m margin 17.8; large footprint includes additions per nomination boundary. Identity_held name/size convergence (score<34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 109.4m at 0.0deg, v depth 73.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="01000071"; NAME='Bizzell Library, University of Oklahoma'; GERS="31ad1331-3b67-4d41-a093-db81a313eeb6"
ANG=0.00; EAVE=11.0; TOTAL=13.5; W=109.44; D=73.52
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.44601246,35.20804612)
FOOTPRINTS=[{'gersId': '31ad1331-3b67-4d41-a093-db81a313eeb6', 'version': 2, 'outline': [[-97.4463534, 35.2083553], [-97.4464539, 35.2083553], [-97.4464539, 35.2082783], [-97.4464957, 35.2082783], [-97.4464957, 35.2080979], [-97.4464957, 35.207921], [-97.4464539, 35.207921], [-97.4464539, 35.2078287], [-97.4462289, 35.2078287], [-97.4461504, 35.2078287], [-97.4461504, 35.207921], [-97.4461107, 35.207921], [-97.4461107, 35.2079449], [-97.4459998, 35.2079449], [-97.4459998, 35.2078287], [-97.4460333, 35.2078287], [-97.4460333, 35.2077141], [-97.4457028, 35.2077161], [-97.445372, 35.2077141], [-97.445372, 35.2078287], [-97.4453971, 35.2078287], [-97.4453971, 35.2079449], [-97.4453249, 35.2079449], [-97.4452925, 35.2079449], [-97.4452925, 35.2079786], [-97.4452925, 35.2082356], [-97.4460835, 35.2082356], [-97.4460835, 35.20821], [-97.4461107, 35.20821], [-97.4461107, 35.2082783], [-97.4461504, 35.2082783], [-97.4461504, 35.2083553], [-97.4462383, 35.2083553], [-97.4462383, 35.2083792], [-97.4463534, 35.2083792], [-97.4463534, 35.2083553]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002400000057ddd90d915c58c061b9ef62ab9a4140fcea60b3925c58c061b9ef62ab9a4140fcea60b3925c58c0b67b03dda89a41407f53b362935c58c0b67b03dda89a41407f53b362935c58c0e26eb5f3a29a41407f53b362935c58c06893c3279d9a4140fcea60b3925c58c06893c3279d9a4140fcea60b3925c58c0c9d57e219a9a4140ec01a9038f5c58c0c9d57e219a9a41403a4668ba8d5c58c0c9d57e219a9a41403a4668ba8d5c58c06893c3279d9a414053b9e4138d5c58c06893c3279d9a414053b9e4138d5c58c05c6f40f09d9a414071c1be428b5c58c05c6f40f09d9a414071c1be428b5c58c0c9d57e219a9a4140531b41cf8b5c58c0c9d57e219a9a4140531b41cf8b5c58c083352960969a4140156f0965865c58c0242df070969a414077a38ff9805c58c083352960969a414077a38ff9805c58c0c9d57e219a9a4140ed8ed662815c58c0c9d57e219a9a4140ed8ed662815c58c05c6f40f09d9a41400c660234805c58c05c6f40f09d9a4140dc291dac7f5c58c05c6f40f09d9a4140dc291dac7f5c58c049a2f20a9f9a4140dc291dac7f5c58c075eed176a79a414041f2cea18c5c58c075eed176a79a414041f2cea18c5c58c09f5912a0a69a414053b9e4138d5c58c09f5912a0a69a414053b9e4138d5c58c0b67b03dda89a41403a4668ba8d5c58c0b67b03dda89a41403a4668ba8d5c58c061b9ef62ab9a4140402e162b8f5c58c061b9ef62ab9a4140402e162b8f5c58c055956c2bac9a414057ddd90d915c58c055956c2bac9a414057ddd90d915c58c061b9ef62ab9a4140",-97.44601246,35.20804612)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,23.53,over=0.4)
    s.box(-4.5,4.5,D2-0.5,D2+1.6,0,13.2,mat='wall')
    for u in (-5.6,5.6):
        s.cyl(u,D2+0.6,1.7,0,12.6,mat='wall',seg=8)
        s.cone(u,D2+0.6,1.9,12.6,14.2,mat='roof',seg=8)
    # Stage 2: openings/features
    for t in (0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962):
        if abs(t-0.5)>0.08 or 1.2>3.5: s.win(F,t,0.95,1.2,4.2,'gothic')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.2,4.2,'gothic'); s.win(Rt,t,1.0,1.2,4.2,'gothic')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.0,1.2,4.2,'gothic')
    for t in (0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962):
        if abs(t-0.5)>0.08 or 5.6>3.5: s.win(F,t,0.95,5.6,9.6,'gothic')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,5.6,9.6,'gothic'); s.win(Rt,t,1.0,5.6,9.6,'gothic')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.0,5.6,9.6,'gothic')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,3.0,0.2,4.8,'gothic')
    s.band(-W2,W2,-D2,D2,10.4,11.0,mat='trim',off=0.15)
    for i in range(16): s.box(-W2+i*(2*W2/15)-0.4,-W2+i*(2*W2/15)+0.4,D2,D2+0.3,11.0,11.7,mat='trim')
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.5m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
