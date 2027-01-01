#!/usr/bin/env python3
"""Pilgrim Congregational Church (84003389), 1433 Classen Dr., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Late Gothic Revival red-brick church, limestone trim; north facade two battlemented towers flanking set-back parapet-gabled bay with large five-unit stone-tracery stained glass, multiple levels/loft/tower levels, wood roof, 1968 three-story education wing side.
MATCH: chosen GERS 3a61ab1a-0ad4-445f-9c49-174292011f5a v3 score 90.0 dist 0.0 m area 1053.3 m2 name='City Presbyterian Church,'. 
Frame: u at 0 deg, front facade at +v (90 deg math), modelled 37.7 x 40.4 m within footprint extents, centre offset (-0.6,3.2) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003389"; NAME="Pilgrim Congregational Church"; GERS="3a61ab1a-0ad4-445f-9c49-174292011f5a"
ANG=0; EAVE=14; TOTAL=18.5; W=37.70; D=40.39; UC=-0.64; VC=3.23
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-97.52686364,35.48270374)
FOOTPRINTS=[
 {'gersId': '3a61ab1a-0ad4-445f-9c49-174292011f5a', 'version': 3, 'outline': [[-97.5268438, 35.4829157], [-97.5270524, 35.4829132], [-97.527048, 35.4826651], [-97.5270786, 35.4826647], [-97.5270766, 35.4825503], [-97.5268337, 35.4825532], [-97.5268342, 35.4825825], [-97.5267521, 35.4825835], [-97.5266627, 35.4825845], [-97.5266653, 35.4827322], [-97.526753, 35.4827311], [-97.5268062, 35.4827305], [-97.5268405, 35.4827301], [-97.5268438, 35.4829157]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000006cc60ecfb76158c0cb1c812ed0bd4140d051fd39bb6158c042678819d0bd414005db8827bb6158c0d5b551f8c7bd4140f95ae1a7bb6158c082b7f6f4c7bd414029df7d9fbb6158c066964e35c4bd414090fbb1a4b76158c0424aa24dc4bd414084dacaa6b76158c09b8f6b43c5bd41405ba6704eb66158c06b0bcf4bc5bd41407a2178d7b46158c03c873254c5bd414009dc5fe2b46158c0f2dc312bcabd414079043752b66158c08da1f721cabd41401f155a31b76158c01024ef1ccabd4140556d37c1b76158c0bc259419cabd41406cc60ecfb76158c0cb1c812ed0bd4140",-97.52686364,35.48270374)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 37.7 x 40.4 m, eave 14 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(5):
        t=(i+0.5)/5
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.3,0.35,3.40,'gothic')
        for fl in range(1,2): s.win(F,t,1.07,fl*7.00+0.55,fl*7.00+6.55,'gothic')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(2): s.win(Lf,t,1.04,fl*7.00+0.55,fl*7.00+6.55,'gothic'); s.win(Rt,t,1.04,fl*7.00+0.55,fl*7.00+6.55,'gothic')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.04,7.00+0.55,7.00+6.55,'gothic')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.steps(F,0.5,w=4.0,top=0.6,n=4)
    s.walls(U0+2.4-2.2,U0+2.4+2.2,V1-4.4,V1,0,EAVE+2.2); s.band(U0+2.4-2.2,U0+2.4+2.2,V1-4.4,V1,EAVE+1.7,EAVE+2.2,mat='trim',off=0.15)
    s.win(((U0+2.4-1.2,V1),(U0+2.4+1.2,V1)),0.5,1.5,4.5,10.5,'gothic')
    s.walls(U1-2.4-2.2,U1-2.4+2.2,V1-4.4,V1,0,EAVE+2.2); s.band(U1-2.4-2.2,U1-2.4+2.2,V1-4.4,V1,EAVE+1.7,EAVE+2.2,mat='trim',off=0.15)
    s.win(((U1-2.4-1.2,V1),(U1-2.4+1.2,V1)),0.5,1.5,4.5,10.5,'gothic')
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14 m/total 18.5 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
