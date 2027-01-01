#!/usr/bin/env python3
"""Claremore Auto Dealership (95000042), 625 W. Will Rogers Blvd., Claremore.
Evidence: c.1930 Claremore Auto Dealership, 1-story L-shaped Pueblo Deco stucco, red tile parapet coping, crenelated pilasters, diamond/ziggurat tile motifs, 3 service bays shorter leg aluminum overhead doors alternating 12-light casements, showroom windows, red brick rear. Photos p1 front/p3 rear viewed.
Match: REJECT nearest 87m2 strip fragment; choose L-shaped 630m2 candidate score1.2 dist38.8m by size/shape convergence, identity_held. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 57.79m at 57.5deg, v depth 16.07m, front facade at +v, centre offset (-6.25,-2.71).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000042"; NAME='Claremore Auto Dealership'; GERS="0c037bf7-6fab-4c3a-9b1a-fbc824868f57"
ANG=57.5; EAVE=4.2; TOTAL=5.0; W=57.79; D=16.07; CU=-6.25; CV=-2.71
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.55, 0.28, 0.2, 1]; ACCENT=[0.6, 0.25, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-95.61710483,36.31265708)
FOOTPRINTS=[{"gersId": "0c037bf7-6fab-4c3a-9b1a-fbc824868f57", "version": 2, "outline": [[-95.6173328, 36.3123917], [-95.6172085, 36.3123417], [-95.6169333, 36.3127855], [-95.6169357, 36.3127864], [-95.6169205, 36.312811], [-95.6169986, 36.312842], [-95.6170198, 36.3128203], [-95.6170265, 36.312823], [-95.6171704, 36.312591], [-95.6172152, 36.312609], [-95.6172552, 36.3125445], [-95.6172415, 36.3125389], [-95.6173328, 36.3123917]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e1af6e6182e757c05b858373fc2742400c94145880e757c0a95615d0fa2742400ed4ced57be757c0dd94f25a0928424008cfdfdf7be757c019517f6209284240d9ee1ea07be757c01f6adb300a284240612bb2e77ce757c05a68e7340b284240017f9d407de757c03003df7e0a284240fb90b75c7de757c0e33785950a284240cb0347b87fe757c010035dfb0228424006a62e7480e757c0b7b75b92032842404d52f41b81e757c0b8054b7501284240fa0e7ee280e757c0291d514601284240e1af6e6182e757c05b858373fc274240",-95.61710483,36.31265708)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958]:  # front floor 1
        if abs(t-0.5)>0.6/12: s.win(F,t,2.2,0.35,3.65)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.35,3.65); s.win(Rt,t,0.95,0.35,3.65)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.35,3.65)  # rear floor 1
    s.win(F,0.5,1.7,0.12,2.7,'door')  # main entry
    s.win(F,0.22,2.6,0.1,2.6,'door')  # service bay overhead door
    s.win(F,0.5,2.6,0.1,2.6,'door')  # service bay overhead door
    s.win(F,0.78,2.6,0.1,2.6,'door')  # service bay overhead door
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,3.75,4.15,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,4.85,5.35,mat="trim",off=0.1)  # parapet coping
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.0m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
