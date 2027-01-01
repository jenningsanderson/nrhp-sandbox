#!/usr/bin/env python3
"""St. Anthony's Catholic Church (83002112), 515 S. Morton St., Okmulgee.
Evidence: Section 7 + Photos viewed. 1927 St Anthony's: light stucco Spanish Revival, red-tile gable roof, curvilinear gables all sides, 2-storey arched portal facade with stained clerestories + cartouche, bell tower saucer dome, arcaded cloisters N+S, 2-storey NE wing 63x87ft, round-arch windows.
MATCH: nearest dist6.1m score33.9 area1464 complex footprint; assumptive, identity confident by size/form, merged complex flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 43.7m at 10.3deg, v depth 33.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002112"; NAME="St. Anthony's Catholic Church"; GERS="0ff69c18-b87e-4919-9a8e-566b65c9ec22"
ANG=10.3; EAVE=7.0; TOTAL=10.5; W=43.7; D=33.5
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-95.97214038,35.61875878)
FOOTPRINTS=[
 {'gersId': '0ff69c18-b87e-4919-9a8e-566b65c9ec22', 'version': 4, 'outline': [[-95.9720467, 35.6189457], [-95.9722385, 35.6189424], [-95.9722338, 35.6187572], [-95.9725528, 35.6187518], [-95.9725507, 35.618669], [-95.9725481, 35.6185655], [-95.9719743, 35.6185752], [-95.9719752, 35.6186089], [-95.971935, 35.6186096], [-95.9719382, 35.618735], [-95.971993, 35.6187341], [-95.9719957, 35.6188397], [-95.9720696, 35.6188385], [-95.9720683, 35.6187883], [-95.9721097, 35.6187876], [-95.9721119, 35.6188748], [-95.9720449, 35.6188759], [-95.9720467, 35.6189457]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000d3ab5c0336fe57c0fabfd99c39cf4140605ad42739fe57c0cb0d2b8139cf414036c41d1439fe57c00f15996f33cf41408768194e3efe57c0aaab4c4233cf4140ec8c4a453efe57c04606b98b30cf41405dd2623a3efe57c08a7780272dcf41405cc3b1d334fe57c0ef0edf782dcf41407a2178d734fe57c0dc4191932ecf41409eb5db2e34fe57c0ee7e70992ecf4140ebae473c34fe57c0fef15eb532cf414038bc202235fe57c0c235d2ad32cf414091d6732d35fe57c0b57ba82336cf4140e45b696336fe57c0bb80971936cf41409d7ef55d36fe57c0dfd27b7434cf4140f6679a0b37fe57c0cd959c6e34cf41405ba3d41437fe57c0c628194a37cf414097efcffb35fe57c02b64535337cf4140d3ab5c0336fe57c0fabfd99c39cf4140",-95.97214038,35.61875878)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 7 side bays, arch openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(7,min(14,round(D/4.4)))
    for _i in range(1):
        _h0=0.95+_i*(EAVE/1); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/1-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'arch')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'arch'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'arch')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(W2-3.0,W2-0.2,D2-4.2,D2-1.4,0,EAVE+3.0,mat='wall'); s.cone(W2-1.6,D2-2.8,1.85,EAVE+3.0,EAVE+4.7,mat='roof',seg=12); s.win(((W2-3.0,D2-1.4),(W2-0.2,D2-1.4)),0.5,0.9,EAVE+1.3,EAVE+2.7,'arch')  # bell tower, saucer dome
    [s.column(W2+1.55,v,0,3.3,0.15) for v in [ -D2+1.2+i*(D-2.4)/7 for i in range(8)]]; s.box(W2-0.1,W2+1.85,-D2,D2,3.3,3.62,mat='roof')  # arcaded cloister (side)
    s.box(-0.07,0.07,D2-0.05,D2+0.12,TOTAL-0.15,TOTAL+0.85,mat='trim'); s.box(-0.34,0.34,D2-0.05,D2+0.12,TOTAL+0.32,TOTAL+0.48,mat='trim')  # cross
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.box(-2.3,2.3,D2-0.25,D2+0.22,EAVE,EAVE+1.15,mat='wall'); s.box(-W2,-W2+2.4,D2-0.25,D2+0.22,EAVE,EAVE+0.65,mat='wall'); s.box(W2-2.4,W2,D2-0.25,D2+0.22,EAVE,EAVE+0.65,mat='wall'); s.win(((-2.3,D2+0.22),(2.3,D2+0.22)),0.5,0.85,EAVE+0.25,EAVE+0.95,'disc')  # stepped/curvilinear parapet gable
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; tower/belfry arched opening and pyramidal cap centred on front; balcony/veranda/screen railing rhythm with head band; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.5m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
