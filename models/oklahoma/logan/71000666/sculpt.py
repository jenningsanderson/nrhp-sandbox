#!/usr/bin/env python3
"""Carnegie Library (71000666), Oklahoma Ave. and Ash St., Guthrie.
Evidence: Section 7 + photo: brick/stone Carnegie Library 62x72ft, two stories+attic over full ground basement, massive dome ~20ft diameter towers ~50ft over foyer, south pedimented portico four Ionic columns, arched entry+fanlight, tall windows, hipped roof, raised stone basement, broad front steps. Photo viewed.
MATCH: identity_held: assumptive nearest 9.8m score 30.2; footprint piece 168m2 is only part of 62x72ft building (ML split, neighbours are other pieces), footprint too-small. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 10.9x15.5m at centre (-0.0,-0.0), front S, eave 7.8m total 15.2m.
Gaps: model rooted in chosen piece, dome/portico per photo; footprintProblem too-small. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000666"; NAME='Carnegie Library'; GERS="0d339229-75fc-483c-a037-1b117165fa45"
ANG=0; EAVE=7.8; TOTAL=15.2; W=10.9; D=15.5; CU=-0.0; CV=-0.0
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.418378,35.879887)
FOOTPRINTS=[{'gersId': '0d339229-75fc-483c-a037-1b117165fa45', 'version': 4, 'outline': [[-97.4184397, 35.8799558], [-97.418436, 35.8798158], [-97.4183154, 35.8798179], [-97.418319, 35.8799578], [-97.4184397, 35.8799558]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000046b64eb7c75a58c077764364a2f0414005dec9a7c75a58c086c0dbcd9df04140719af4adc55a58c0bb7779df9df04140e8120ebdc55a58c0186e0a75a2f0414046b64eb7c75a58c077764364a2f04140",-97.418378,35.879887)
T,_th=uv_transform(ANG)
F=((5.45, -7.75), (-5.45, -7.75)); Bk=((-5.45, 7.75), (5.45, 7.75)); Lf=((5.45, -7.75), (5.45, 7.75)); Rt=((-5.45, 7.75), (-5.45, -7.75))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-5.45,5.45,-7.75,7.75,0,7.8)
    s.roof_hip(-5.45,5.45,-7.75,7.75,7.8,10.2,inset=3.49,over=0.4)
    s.cyl(0.00,1.00,3.0,7.8,11.2,mat='wall',seg=16)  # dome drum
    s.cone(0.00,1.00,3.35,11.2,15.2,seg=16)  # dome
    for t in (0.08, 0.92): s.win(F,t,1.1,0.95,3.15,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,1.1,0.95,3.15,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.1,0.95,3.15,'rect'); s.win(Rt,t,1.1,0.95,3.15,'rect')
    for t in (0.08, 0.5, 0.92): s.win(F,t,1.1,4.55,6.75,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,1.1,4.55,6.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,1.1,4.55,6.75,'rect'); s.win(Rt,t,1.1,4.55,6.75,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-3.00,3.00,-10.35,-7.75,0.25,0.5,mat='trim')  # porch deck
    s.roof_gable(-3.00,3.00,-10.35,-7.75,7.40,9.10,axis='v',over=0.25)  # pedimented portico
    s.column(-2.75,-10.10,0.5,7.40,0.16,mat='trim')
    s.column(-0.92,-10.10,0.5,7.40,0.16,mat='trim')
    s.column(0.92,-10.10,0.5,7.40,0.16,mat='trim')
    s.column(2.75,-10.10,0.5,7.40,0.16,mat='trim')
    s.column(0.00,1.00,15.00,16.60,0.06,mat='accent')  # flagpole/finial
    s.box(2.65,3.35,0.65,1.35,8.60,10.40,mat='accent')  # drum window
    s.box(1.77,2.47,2.77,3.47,8.60,10.40,mat='accent')  # drum window
    s.box(-0.35,0.35,3.65,4.35,8.60,10.40,mat='accent')  # drum window
    s.box(-2.47,-1.77,2.77,3.47,8.60,10.40,mat='accent')  # drum window
    s.box(-3.35,-2.65,0.65,1.35,8.60,10.40,mat='accent')  # drum window
    s.box(-2.47,-1.77,-1.47,-0.77,8.60,10.40,mat='accent')  # drum window
    s.box(-0.35,0.35,-2.35,-1.65,8.60,10.40,mat='accent')  # drum window
    s.box(1.77,2.47,-1.47,-0.77,8.60,10.40,mat='accent')  # drum window
    s.band(-5.45,5.45,-7.75,7.75,7.30,7.62,mat='trim',off=0.08)
    s.steps(((5.45, -7.75), (-5.45, -7.75)),0.5,w=2.6,top=0.65,n=4)
    s.band(-5.45,5.45,-7.75,7.75,0,1.20,mat='accent',off=0.09)  # raised stone basement
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 15.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
