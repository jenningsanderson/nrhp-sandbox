#!/usr/bin/env python3
"""El Reno Hotel (79001988), 300 S. Choctaw St., El Reno.
Evidence: Section 7 + gingerbread detail photo viewed. 1892 El Reno Hotel: modest 2-storey frame rectangular box SW corner Choctaw/Wade, gingerbread porches full length N+E fronts, separate outside doors N, hipped/low roof inferred, painted frame.
MATCH: matches: no candidates. Rescued: nearest 118m2 rejected too small; chosen 174m2 16x13m W-SW dist39m by size/corner, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.6m at 19.8deg, v depth 11.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="79001988"; NAME="El Reno Hotel"; GERS="a03127b8-17d4-4352-bc3b-7a5405ecfcd1"
ANG=19.8; EAVE=6.8; TOTAL=8.8; W=14.6; D=11.9
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-97.95516222,35.53070903)
FOOTPRINTS=[
 {'gersId': 'a03127b8-17d4-4352-bc3b-7a5405ecfcd1', 'version': 4, 'outline': [[-97.9552424, 35.5307124], [-97.9552439, 35.5306491], [-97.9550685, 35.5306465], [-97.9550658, 35.5307666], [-97.9551757, 35.5307682], [-97.955177, 35.5307114], [-97.9552424, 35.5307124]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002af004b1227d58c074ca4862eec34140068d4fb7227d58c06f13494fecc34140253ca1d71f7d58c0529e7939ecc34140cc214ecc1f7d58c09167f228f0c34140c55b4299217d58c0de605e36f0c341400d39b69e217d58c0a44ee559eec341402af004b1227d58c074ca4862eec34140",-97.95516222,35.53070903)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 2 storey(s), 5 front bays, 4 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(5,min(16,round(W/4.4))); _sb=max(4,min(14,round(D/4.4)))
    for _i in range(2):
        _h0=0.95+_i*(EAVE/2); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/2-1.05))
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
    s.box(-W2*0.9,W2*0.9,D2,D2+2.0,0.0,0.32,mat='trim'); s.box(W2,W2+1.8,-D2*0.8,D2+2.0,0.0,0.32,mat='trim'); [s.column(u,D2+1.75,0.32,3.1,0.12) for u in (-W2*0.82,-W2*0.42,0,W2*0.42,W2*0.82)]; [s.column(W2+1.55,v,0.32,3.1,0.12) for v in (-D2*0.6,0,D2*0.6)]; s.box(-W2*0.94,W2*0.94,D2-0.1,D2+2.15,3.1,3.36,mat='roof'); s.box(W2-0.1,W2+1.95,-D2*0.85,D2+2.15,3.1,3.36,mat='roof')  # wraparound porch
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.8m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
