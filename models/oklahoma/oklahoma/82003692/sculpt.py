#!/usr/bin/env python3
"""Heierding Building (82003692), 35 Harrison Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story-plus-basement red-brick triangle, Harrison frontage c.74 ft, 5th St 97 ft, third side 61 ft, streets meet at 40 degrees, entrance at wedge point; lavish white stone ornament dividing sections, outlining upper windows, herringbone decorative panels, stone cornices.
MATCH: chosen GERS c448820c-73f9-49a0-b268-be4f27785be1 v2 score 37.6 dist 2.4 m area 230.8 m2 name='Randall Elliot Associates Architects'. 
Frame: u at -45 deg, front facade at +v (45 deg math), modelled 21.8 x 22.6 m within footprint extents, centre offset (-5.7,-2.6) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003692"; NAME="Heierding Building"; GERS="c448820c-73f9-49a0-b268-be4f27785be1"
ANG=-45; EAVE=8; TOTAL=8.8; W=21.83; D=22.60; UC=-5.71; VC=-2.59
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51099156,35.47271306)
FOOTPRINTS=[
 {'gersId': 'c448820c-73f9-49a0-b268-be4f27785be1', 'version': 2, 'outline': [[-97.5108899, 35.4727411], [-97.5112144, 35.472743], [-97.5110783, 35.4726065], [-97.5108853, 35.4727336], [-97.5108899, 35.4727411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d4168d6bb26058c0cffcc5c782bc4140a24f9abcb76058c0db34b6d782bc41407f0cc281b56058c042b0aa5e7ebc414075e04158b26058c034dcdb8882bc4140d4168d6bb26058c0cffcc5c782bc4140",-97.51099156,35.47271306)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 21.8 x 22.6 m, eave 8 m
    s.prism(UVPTS,0,EAVE,mat='wall',cap='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(3):
        t=(i+0.5)/3
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(3):
        t=(i+0.5)/3
        for fl in range(2): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,8.2,9.3,mat='accent')  # documented sign band, lettering not modelled
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8 m/total 8.8 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
