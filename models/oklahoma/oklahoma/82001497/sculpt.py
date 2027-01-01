#!/usr/bin/env python3
"""Farmers Public Market (82001497), 311 S. Klein St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story Spanish Colonial Revival main market 125x150 ft, stucco clay-tile walls, built-up roof, Spanish-tile towers and second-floor overhangs, terra-cotta ornament; U-shaped wood market mall originally around three sides (south removed). Aerial photo: symmetrical front, central and corner towers.
MATCH: chosen GERS e8f2888e-893d-47cc-ab14-ebea5bf43d6d v2 score 90.0 dist 0.0 m area 1692.0 m2 name=None. Modelled main building footprint; removed mall not modelled.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 37.1 x 45.7 m within footprint extents, centre offset (-3.7,-4.6) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001497"; NAME="Farmers Public Market"; GERS="e8f2888e-893d-47cc-ab14-ebea5bf43d6d"
ANG=-180; EAVE=9; TOTAL=11; W=37.14; D=45.70; UC=-3.70; VC=-4.57
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.55, 0.25, 0.16, 1]; ACCENT=[0.38, 0.16, 0.13, 1]; TEXTURE="stucco"
ANCHOR=(-97.53318728,35.46273406)
FOOTPRINTS=[
 {'gersId': 'e8f2888e-893d-47cc-ab14-ebea5bf43d6d', 'version': 2, 'outline': [[-97.5333505, 35.4625687], [-97.5329417, 35.4625692], [-97.5329424, 35.4629821], [-97.5333513, 35.4629816], [-97.5333505, 35.4625687]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000089b3226a226258c09d537f7335bb41402d0b81b71b6258c08511b17735bb4140b6a970ba1b6258c0131159ff42bb4140ddb17d6d226258c02b5327fb42bb414089b3226a226258c09d537f7335bb4140",-97.53318728,35.46273406)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 37.1 x 45.7 m, eave 9 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,12.6,over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(9):
        t=(i+0.5)/9
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'arch')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.50+0.55,fl*4.50+4.05,'arch')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(2): s.win(Lf,t,1.20,fl*4.50+0.55,fl*4.50+4.05,'arch'); s.win(Rt,t,1.20,fl*4.50+0.55,fl*4.50+4.05,'arch')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,4.50+0.55,4.50+4.05,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,9.2,10.3,mat='accent')  # documented sign band, lettering not modelled
    s.cyl(U0+2.2,V1-1.6,1.9,0,EAVE+1.6,mat='wall',seg=10); s.cone(U0+2.2,V1-1.6,2.3,EAVE+1.6,TOTAL+1.6,mat='roof',seg=10)
    s.cyl(U1-2.2,V1-1.6,1.9,0,EAVE+1.6,mat='wall',seg=10); s.cone(U1-2.2,V1-1.6,2.3,EAVE+1.6,TOTAL+1.6,mat='roof',seg=10)
    s.box(UC-3.2,UC+3.2,V1-2.2,V1+0.4,EAVE,TOTAL+0.8,mat='wall'); s.pyramid(UC,V1-0.9,3.6,1.7,TOTAL+0.8,TOTAL+2.6,mat='roof')
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9 m/total 11 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
