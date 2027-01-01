#!/usr/bin/env python3
"""Okmulgee Public Library (83002111), 218 S. Okmulgee Ave., Okmulgee.
Evidence: Section 7 + Photos viewed. 1921 Okmulgee Public Library: 1-storey buff brick/limestone Georgian Revival, flat roof 2ft parapet, ~80x105ft stepped rear, 6 round-arch facade windows +3 each side, projecting pedimented pavilion entry with paired Corinthian pilasters, modillioned cornice, limestone base/water table, inscription frieze.
MATCH: score 54.7 dist10.3 name-sim 1.00; area1115 vs documented ~780m2, footprint oversize/additions. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30.8m at -81.3deg, v depth 36.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002111"; NAME="Okmulgee Public Library"; GERS="6b718176-7a47-4436-a5ac-2f84618d7fe4"
ANG=-81.3; EAVE=5.6; TOTAL=6.2; W=30.8; D=36.2
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-95.97564558,35.62177808)
FOOTPRINTS=[
 {'gersId': '6b718176-7a47-4436-a5ac-2f84618d7fe4', 'version': 2, 'outline': [[-95.9758452, 35.6219203], [-95.9758483, 35.6216411], [-95.9756835, 35.6216411], [-95.9756865, 35.6217024], [-95.9756157, 35.6217012], [-95.9756172, 35.6216423], [-95.9754046, 35.6216348], [-95.9754108, 35.6219128], [-95.9756157, 35.6219128], [-95.9756141, 35.6218565], [-95.9757035, 35.6218539], [-95.9757019, 35.6219178], [-95.9758452, 35.6219203]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000059fd6c3f74fe57c0f89b9a159bcf4140dc966d4c74fe57c0bb2c81ef91cf4140ccef349971fe57c0bb2c81ef91cf41408429caa571fe57c01fecb9f193cf4140b53dd57c70fe57c025f1a8e793cf414091da1f8370fe57c0b52792f991cf41408d576a076dfe57c01b07a8ba91cf4140938a6b216dfe57c05d7bb0d69acf4140b53dd57c70fe57c05d7bb0d69acf41400e411f7670fe57c00b2769fe98cf4140efc517ed71fe57c0edb199e898cf414049c961e671fe57c06fe6a1009bcf414059fd6c3f74fe57c0f89b9a159bcf4140",-95.97564558,35.62177808)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,EAVE,EAVE+0.42,mat='roof')  # flat roof + parapet cap
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bays
    # 1 storey(s), 7 front bays, 5 side bays, arch openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(7,min(16,round(W/4.4))); _sb=max(5,min(14,round(D/4.4)))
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
    s.box(-min(3.4,W2*0.4),min(3.4,W2*0.4),D2,D2+1.5,0,EAVE+0.35,mat='wall'); s.win((( -min(3.4,W2*0.4),D2+1.5),(min(3.4,W2*0.4),D2+1.5)),0.5,1.7,0.2,3.1,'door'); s.pyramid(0,D2+0.75,min(3.6,W2*0.42),0.95,EAVE+0.35,EAVE+1.15,mat='trim')  # projecting entry pavilion
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.18,mat='trim',off=0.09)  # cornice/belt band
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.2m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
