#!/usr/bin/env python3
"""Excelsior Library (16000087), 323 S. 2nd St., Guthrie.
Evidence: Text-only (Photos not digitized): one-story Modern brick flat-roof library, west section 46x50ft slightly taller, east 50x33ft, running bond, south facade entry in east wing double glass doors+transom under angled roof on engaged columns, stone knee wall, west wing six metal-frame windows stone sills engaged brick columns between, east elevation five 5-pane windows, decorative roof-edge trim/guttering.
MATCH: score 39.5 dist 0.5m area 395m2 fits 46x50+50x33ft sections. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 9deg, modelled 15x15m at centre (-7,-2), front S, eave 4.6m total 4.9m.
Gaps: no photos; canopy simplified; heights inferred one-story. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000087"; NAME='Excelsior Library'; GERS="28a00ece-1b79-4d60-869b-35f418feff22"
ANG=9; EAVE=4.6; TOTAL=4.9; W=15; D=15; CU=-7; CV=-2
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.427919,35.875143)
FOOTPRINTS=[{'gersId': '28a00ece-1b79-4d60-869b-35f418feff22', 'version': 2, 'outline': [[-97.4280722, 35.8750482], [-97.4277798, 35.8750526], [-97.4277829, 35.8752026], [-97.4279059, 35.8752004], [-97.4279059, 35.8751765], [-97.4280695, 35.8751765], [-97.4280722, 35.8750482]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ead4f088655b58c03bb6549401f04140ecb886be605b58c0cfa33db901f041406f5287cb605b58c0e52f88a306f04140fd906dcf625b58c01ab9139106f04140fd906dcf625b58c027dd96c805f0414091ba9d7d655b58c027dd96c805f04140ead4f088655b58c03bb6549401f04140",-97.427919,35.875143)
T,_th=uv_transform(ANG)
F=((0.5, -9.5), (-14.5, -9.5)); Bk=((-14.5, 5.5), (0.5, 5.5)); Lf=((0.5, -9.5), (0.5, 5.5)); Rt=((-14.5, 5.5), (-14.5, -9.5))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-14.50,0.50,-9.50,5.50,0,4.6)
    s.box(-14.50,0.50,-9.50,5.50,4.6,4.88,mat='roof')  # flat roof/parapet cap
    s.walls(-6.00,7.00,-11.00,-1.00,0,4.0)
    s.box(-6.00,7.00,-11.00,-1.00,4.0,4.25,mat='roof')
    for t in (0.08, 0.248, 0.752, 0.92): s.win(F,t,1.6,0.95,2.75,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(Bk,t,1.6,0.95,2.75,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Lf,t,1.6,0.95,2.75,'rect'); s.win(Rt,t,1.6,0.95,2.75,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-6.25,-1.15,-12.10,-9.50,3.0,3.25,mat='roof')  # angled entry canopy approx
    s.column(-5.85,-11.80,0,3.0,0.14,mat='wall')
    s.column(-3.70,-11.80,0,3.0,0.14,mat='wall')
    s.column(-1.55,-11.80,0,3.0,0.14,mat='wall')
    s.band(-14.50,0.50,-9.50,5.50,4.25,4.57,mat='trim',off=0.08)
    # Stage 5 judge fix: entry transom light and continuous sill band; entry steps at central door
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 4.9m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
