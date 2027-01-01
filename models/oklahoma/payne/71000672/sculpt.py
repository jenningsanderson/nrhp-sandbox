#!/usr/bin/env python3
"""Old Central, Oklahoma State University (71000672), Oklahoma State University campus, Stillwater.
Evidence: Old Central OSU pressed red brick and native sandstone, approx 67ft square, gabled roof topped by belfry and bell, ventilation tower and two chimneys, stone stairway NW corner, main south entrance with sub-ground basement stair, original window/door openings. Text and Photos PDF read/viewed (sheet).
MATCH: named 'Old Central' candidate score28.2 dist11.8m area370.2 bbox22x21m = 67ft square; name+size convergence, identity_held (score<34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.5m at 175.4deg, v depth 22.3m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="71000672"; NAME='Old Central, Oklahoma State University'; GERS="c38904a5-9f4a-42fd-97bb-1ede104e0d18"
ANG=175.44; EAVE=9.2; TOTAL=13.2; W=22.49; D=22.35
WALL=[0.54, 0.3, 0.24, 1]; ROOF=[0.36, 0.34, 0.34, 1]; ACCENT=[0.78, 0.68, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-97.06658826,36.12081793)
FOOTPRINTS=[{'gersId': 'c38904a5-9f4a-42fd-97bb-1ede104e0d18', 'version': 2, 'outline': [[-97.0666594, 36.1208714], [-97.0667068, 36.1208707], [-97.0667063, 36.1207995], [-97.0666968, 36.1207997], [-97.066696, 36.1207088], [-97.0665591, 36.1207107], [-97.066559, 36.1207482], [-97.0664679, 36.1207478], [-97.0664658, 36.1208223], [-97.066472, 36.1208233], [-97.0664724, 36.1208719], [-97.0665574, 36.1208719], [-97.0665571, 36.1209026], [-97.0666596, 36.1209022], [-97.0666594, 36.1208714]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000025bec925444458c0c802cbb6780f4240ef1a99ec444458c0b6c5ebb0780f4240fb3b80ea444458c0c3efa65b760f4240ddafa7c2444458c0ed6e545d760f424089b14cbf444458c0722bce62730f424014701981424458c07d63be72730f42404910ae80424458c0830651ad740f4240f72e9402414458c02f08f6a9740f42405c53c5f9404458c05290e91a770f42406286c613414458c0220c4d23770f42408b057415414458c0b0c0fcba780f4240a213f879424458c0b0c0fcba780f424043f4b578424458c02d8084bc790f4240b97da026444458c0da8129b9790f424025bec925444458c0c802cbb6780f4240",-97.06658826,36.12081793)
T,_th=uv_transform(ANG)
U0=-11.40; U1=11.09; V0=-9.55; V1=12.79; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.4)
    # Stage 2: openings/features
    s.win(F,.5,1.7,.3,3.2,'door')
    for h in (1.4,4.6,7.4):
        for t in (.14,.3,.7,.86): s.win(F,t,1.05,h,h+1.9)
    for seg in (Lf,Rt,Bk):
        for h in (1.4,4.6,7.4):
            for t in (.2,.4,.6,.8): s.win(seg,t,1.05,h,h+1.9)
    # Stage 3: materials/refinement
    s.box(CU-1.7,CU+1.7,CV-1.7,CV+1.7,TOTAL-1.2,TOTAL+1.8,mat='wall')
    s.pyramid(CU,CV,2.15,2.15,TOTAL+1.8,TOTAL+4.2,mat='roof')
    s.cyl(CU,CV,.12,TOTAL+4.0,TOTAL+5.2,mat='trim',seg=6)
    s.chimney(U0+W*.2,CV,11.0,14.2,.85); s.chimney(U1-W*.2,CV,11.0,14.2,.85)
    s.band(U0,U1,V0,V1,8.7,9.2,mat='trim',off=.09)
    s.steps(F,.5,w=3.0,top=.55,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 13.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
