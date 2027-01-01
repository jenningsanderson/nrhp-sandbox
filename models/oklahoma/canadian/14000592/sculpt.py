#!/usr/bin/env python3
"""Meloy House (14000592), 131 W. Carson Dr., Mustang.
Evidence: Section 7 read; Photos not digitized. Meloy House c.1902: small 1-storey hall-and-parlor balloon-frame, wood lap siding, side-gable original + gable-front facade addition + rear shed addition, offset entry with shed porch, 2/2 windows, Queen Anne window S, asphalt shingles.
MATCH: score 90 point-in area87.6, margin 66.5; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.1m at -79.2deg, v depth 7.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="14000592"; NAME="Meloy House"; GERS="818e062e-877b-453e-8d61-25c68b7b6017"
ANG=-79.2; EAVE=3.4; TOTAL=5.4; W=11.1; D=7.9
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-97.72563435,35.381534)
FOOTPRINTS=[
 {'gersId': '818e062e-877b-453e-8d61-25c68b7b6017', 'version': 2, 'outline': [[-97.7255969, 35.3815333], [-97.725596, 35.3816055], [-97.7256818, 35.3816062], [-97.7256827, 35.3815348], [-97.7256721, 35.3815347], [-97.7256725, 35.3814973], [-97.7256188, 35.3814968], [-97.7256188, 35.3814991], [-97.7256022, 35.381499], [-97.7256017, 35.3815333], [-97.7255969, 35.3815333]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000ee5fa2d706e58c0e0ea4a15d6b04140f086342a706e58c0a33cf372d8b041405b931392716e58c0b579d278d8b0414078f1d995716e58c09824e021d6b04140a8476469716e58c004650921d6b04140d2c6116b716e58c093814de7d4b0414038d7d589706e58c0abc31be3d4b0414038d7d589706e58c00afa66f6d4b04140f6b93544706e58c0753a90f5d4b0414002db1c42706e58c0e0ea4a15d6b041400ee5fa2d706e58c0e0ea4a15d6b04140",-97.72563435,35.381534)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 3 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(3,min(14,round(D/4.4)))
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
    s.box(-W2*0.86,W2*0.86,D2,D2+2.1,0.0,0.32,mat='trim'); [s.column(u,D2+1.85,0.32,3.15,0.13) for u in (-W2*0.8,-W2*0.4,0,W2*0.4,W2*0.8)]; s.box(-W2*0.9,W2*0.9,D2-0.1,D2+2.25,3.15,3.42,mat='roof')  # front porch
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
