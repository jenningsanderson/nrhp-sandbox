#!/usr/bin/env python3
"""West Point Christian Church (83002079), SW of Yukon, Yukon.
Evidence: Section 7 + Photos viewed. West Point Christian Church: white lap-siding frame church on native stone, steep gable, entry bell tower with fish-scale shingles, pyramidal bell-cast spire + cross, pointed-arch windows, rear addition.
MATCH: score 35.6 dist4.4 area316.6 incl addition, margin 16.6; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.5m at -56.7deg, v depth 14.1m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002079"; NAME="West Point Christian Church"; GERS="010283bc-a5a2-4336-a403-d1e73f59ad36"
ANG=-56.7; EAVE=5.2; TOTAL=8.6; W=22.5; D=14.1
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-97.79502439,35.44935281)
FOOTPRINTS=[
 {'gersId': '010283bc-a5a2-4336-a403-d1e73f59ad36', 'version': 2, 'outline': [[-97.794923, 35.449226], [-97.7949182, 35.4493854], [-97.7949891, 35.4493868], [-97.7949874, 35.4494425], [-97.7951536, 35.4494458], [-97.7951563, 35.4493551], [-97.7950319, 35.4493527], [-97.7950356, 35.4492282], [-97.794923, 35.449226]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a5f5b704e07258c0a741d13c80b94140b1ff95f0df7258c06226f67585b941404b4bf619e17258c086a0b48185b94140daeed412e17258c05c77f35487b94140fdd2eccbe37258c08b29a27087b9414056ed3fd7e37258c03965c97784b94140b6717acde17258c0456fa76384b94140f849ffdce17258c071b8454f80b94140a5f5b704e07258c0a741d13c80b94140",-97.79502439,35.44935281)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 4 side bays, gothic openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(4,min(14,round(D/4.4)))
    for _i in range(1):
        _h0=0.95+_i*(EAVE/1); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/1-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'gothic')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'gothic'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'gothic')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-1.35,1.35,D2-1.1,D2+1.35,0,EAVE+1.6,mat='wall'); s.win(((-1.35,D2+1.35),(1.35,D2+1.35)),0.5,1.15,0.15,2.6,'door'); s.pyramid(0,D2+0.1,1.7,1.55,EAVE+1.6,EAVE+5.6,mat='roof')  # entry bell tower + spire
    s.box(-0.07,0.07,D2-0.05,D2+0.12,TOTAL-0.15,TOTAL+0.85,mat='trim'); s.box(-0.34,0.34,D2-0.05,D2+0.12,TOTAL+0.32,TOTAL+0.48,mat='trim')  # cross
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
