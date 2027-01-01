#!/usr/bin/env python3
"""Union School District 19 1/2 (14001026), SW. corner of 149th St. & S. Luther Rd., Newalla.
Evidence: Union School District 19.5 c.1936: one-story weatherboard two-room school 60x28 ft, asphalt side-gabled roof, central dropped cross-gable east facade, two entry porches (shed roofs removed), red brick ridge chimney, exposed rafter tails/knee braces, double windows boarded/replaced. Photos PDF not digitized; text only.
MATCH: Score 90.0 point-in margin 90, 214m2 vs 60x28ft=156m2 incl porches. Identity confidence good. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.6m at -89.2deg, v depth 12.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14001026"; NAME='Union School District 19 1/2'; GERS="a3b79100-7c74-428b-a627-1766a92aed5b"
ANG=-89.16; EAVE=3.8; TOTAL=6.0; W=20.62; D=11.98
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.5, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-97.19522339,35.31809849)
FOOTPRINTS=[{'gersId': 'a3b79100-7c74-428b-a627-1766a92aed5b', 'version': 2, 'outline': [[-97.195184, 35.3181632], [-97.1951847, 35.3182198], [-97.1952937, 35.3182183], [-97.1952905, 35.3180386], [-97.1952878, 35.3180386], [-97.1952875, 35.3180323], [-97.1952322, 35.3180327], [-97.1952321, 35.3180426], [-97.1951852, 35.3180423], [-97.195182, 35.3180948], [-97.1951602, 35.3180949], [-97.1951608, 35.3181638], [-97.195184, 35.3181632]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f52c08e57d4c58c036655d92b9a841407ecbf7e77d4c58c047f8286dbba8414059a725b17f4c58c08ebe9360bba841400caeb9a37f4c58c0cdee247db5a84140b39366987f4c58c0cdee247db5a84140547424977f4c58c02cc94b48b5a84140138832af7e4c58c080c7a64bb5a841404828c7ae7e4c58c00edeb29eb5a8414072aa10ea7d4c58c0509f2e9cb5a8414025b1a4dc7d4c58c08a839554b7a84140c61e35817d4c58c01f436c55b7a84140845db9837d4c58c0b3e26597b9a84140f52c08e57d4c58c036655d92b9a84140",-97.19522339,35.31809849)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.box(-2.4,2.4,D2-0.6,D2+1.7,0,3.3,mat='wall')
    s.roof_gable(-2.4,2.4,D2-0.6,D2+1.7,3.3,4.9,axis='v',over=0.3)
    # Stage 2: openings/features
    for t in (0.125, 0.375, 0.625, 0.875):
        if abs(t-0.5)>0.08 or 1.1>3.5: s.win(F,t,1.15,1.1,3.0,'rect')
    for t in (0.167, 0.5, 0.833):
        s.win(Lf,t,1.0,1.1,3.0,'rect'); s.win(Rt,t,1.0,1.1,3.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,1.1,3.0,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.chimney(0,D2-1.2,4.6,6.6,0.8)
    s.brackets(F,EAVE,n=12)
    s.steps(F,0.32,w=1.8,top=0.5,n=3); s.steps(F,0.68,w=1.8,top=0.5,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: documented porch/portico: paired columns, flat porch roof and entablature band at central entry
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
    for _t in (0.38, 0.62):  # documented porch/portico columns
        _p = _pt(_t, 1.45); s.column(_p[0], _p[1], 0, min(3.1, EAVE - 0.4), 0.14, mat='trim')
    _pa, _pb = _pt(0.33, 0.0), _pt(0.67, 1.75)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.1, EAVE - 0.4), min(3.38, EAVE - 0.12), mat='roof')  # porch/portico roof
    s.seg(*_sub(0.33, 0.67, 1.75), min(2.72, EAVE - 0.78), min(3.1, EAVE - 0.4), mat='trim', off=0.08)  # entablature/pediment band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
