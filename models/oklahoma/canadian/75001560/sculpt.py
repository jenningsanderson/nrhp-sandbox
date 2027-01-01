#!/usr/bin/env python3
"""Red Cross Canteen (75001560), Rock Island Depot, El Reno.
Evidence: Section 7 + 1918 Photo viewed. Red Cross Canteen: 14x24ft cedar hut, shallow hipped roof, gable sign CANTEEN EL RENO with red cross, small windows/door, beside Rock Island Depot; moved a few feet from original site.
MATCH: matches: no candidates. Rescued nearest dist4.4m area45; depot footprint 702m2 at 10m rejected (separate ref 83002078); identity confident by size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.6m at 24.2deg, v depth 5.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="75001560"; NAME="Red Cross Canteen"; GERS="f9fe664b-916d-4097-aedd-8011e76a1318"
ANG=24.2; EAVE=3.0; TOTAL=4.2; W=7.6; D=5.9
WALL=[0.55, 0.45, 0.35, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.65, 0.15, 0.12, 1]; TEXTURE="wood"
ANCHOR=(-97.95856445,35.5308368)
FOOTPRINTS=[
 {'gersId': 'f9fe664b-916d-4097-aedd-8011e76a1318', 'version': 4, 'outline': [[-97.9586165, 35.5308467], [-97.9585889, 35.5307981], [-97.9585124, 35.5308269], [-97.95854, 35.5308755], [-97.9586165, 35.5308467]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fc3905f9597d58c042d8dfc8f2c34140c0f34185597d58c0b4233031f1c34140dfb36444587d58c025abc722f2c341401afa27b8587d58c0b35f77baf3c34140fc3905f9597d58c042d8dfc8f2c34140",-97.95856445,35.5308368)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 2 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(2,min(14,round(D/4.4)))
    for _i in range(1):
        _h0=0.95+_i*(EAVE/1); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/1-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'rect')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.box(-0.07,0.07,D2-0.05,D2+0.12,TOTAL-0.15,TOTAL+0.85,mat='trim'); s.box(-0.34,0.34,D2-0.05,D2+0.12,TOTAL+0.32,TOTAL+0.48,mat='trim')  # cross
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 4.2m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
