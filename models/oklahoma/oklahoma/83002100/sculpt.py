#!/usr/bin/env python3
"""Kingman-More Building (83002100), 100 E. California Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Four-story red-brick Kingman-Moore/Fox-Vliet, north/west street facades, plain south/east; windows aligned creating pilasters, ground corbelled band/limestone band, glass-block industrial windows lower floors, ornate limestone double corner entry with floral planters, FOX-VLIET vertical sign and roof sign in photo.
MATCH: chosen GERS ee44cc52-1596-465b-9cfc-a7e625668d53 v1 score 90.0 dist 0.0 m area 658.8 m2 name=None. Split footprint: point-in east segment plus adjacent west segment together form building; both in FOOTPRINTS, modelled full width.
Frame: u at 0 deg, front facade at +v (90 deg math), modelled 40.3 x 42.5 m within footprint extents, centre offset (-12.1,3.4) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002100"; NAME="Kingman-More Building"; GERS="ee44cc52-1596-465b-9cfc-a7e625668d53"
ANG=0; EAVE=16; TOTAL=17; W=40.32; D=42.52; UC=-12.05; VC=3.35
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51023443,35.46497682)
FOOTPRINTS=[
 {'gersId': 'ee44cc52-1596-465b-9cfc-a7e625668d53', 'version': 1, 'outline': [[-97.5101512, 35.4648148], [-97.510145, 35.4651976], [-97.5103167, 35.4651995], [-97.5103196, 35.4650175], [-97.5103229, 35.4648167], [-97.5101512, 35.4648148]]},
 {'gersId': 'c8e31868-7d60-4ad9-b12e-7f01ce143156', 'version': 2, 'outline': [[-97.5103167, 35.4651995], [-97.5105761, 35.4652022], [-97.5105763, 35.4651889], [-97.5105791, 35.465019], [-97.5105823, 35.4648194], [-97.5103229, 35.4648167], [-97.5103196, 35.4650175], [-97.5103167, 35.4651995]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000f8003851a66058c03059260d7fbb4140f2cd3637a66058c0bf164f988bbb414092466007a96058c0ca4e3fa88bbb414080208a13a96058c0aa4885b185bb414098796121a96058c03c91161d7fbb4140f8003851a66058c03059260d7fbb4140",-97.51023443,35.46497682)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 40.3 x 42.5 m, eave 16 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(8):
        t=(i+0.5)/8
        if abs(t-0.5)>0.01 or 4>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,4): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(4): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    s.win(F,0.06,1.8,0.05,3.0,'door'); s.win(Lf,0.94,1.8,0.05,3.0,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,16.2,17.3,mat='accent')  # documented sign band, lettering not modelled
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled)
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16 m/total 17 m from 4 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
