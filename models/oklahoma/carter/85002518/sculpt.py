#!/usr/bin/env python3
"""Healdton Oil Field Bunk House (85002518), N of Wilson, Wilson.
Evidence: Healdton oil field bunk house: 25x75 ft one-story board-and-batten, corrugated metal base skirt, low-pitch gable corrugated iron roof with ridge vent (eight 2/2 windows per side), 15ft partial front porch sheet-metal roof four columns, sliding board-and-batten side doors. Photos viewed.
MATCH: Score 24.5 dist 15.5m, 126m2 vs 174m2 documented (footprint too-small/partial). Identity_held assumptive nearest<=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.8m at 91.8deg, v depth 16.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85002518"; NAME='Healdton Oil Field Bunk House'; GERS="95ee6ebb-76c4-4938-8383-6329aee1b106"
ANG=91.78; EAVE=3.6; TOTAL=5.0; W=7.84; D=16.05
WALL=[0.85, 0.82, 0.75, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.55, 0.42, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-97.40954645,34.21722760)
FOOTPRINTS=[{'gersId': '95ee6ebb-76c4-4938-8383-6329aee1b106', 'version': 4, 'outline': [[-97.4096322, 34.2171899], [-97.409458, 34.2171944], [-97.4094607, 34.2172653], [-97.4096349, 34.2172608], [-97.4096322, 34.2171899]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000de98f969375a58c0c1c2eee0cc1b41407ac5538f345a58c0ea6fae06cd1b4140d3dfa69a345a58c01f076f59cf1b414037b34c75375a58c0f559af33cf1b4140de98f969375a58c0c1c2eee0cc1b4140",-97.40954645,34.21722760)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    s.box(-0.8,0.8,-D2*0.55,D2*0.55,TOTAL-0.1,TOTAL+0.75,mat='wall')
    s.roof_gable(-0.8,0.8,-D2*0.55,D2*0.55,TOTAL+0.75,TOTAL+1.25,axis='v',over=0.2)
    # Stage 2: openings/features
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 1.1>3.5: s.win(F,t,1.15,1.1,2.7,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        s.win(Lf,t,1.0,1.1,2.7,'rect'); s.win(Rt,t,1.0,1.1,2.7,'rect')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,1.1,2.7,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,D2+1.9,0.4,3.1,0.09)
    s.box(-3.8,3.8,D2,D2+2.1,3.1,3.3,mat='roof')
    s.steps(F,0.5,w=1.8,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
