#!/usr/bin/env python3
"""DuBois, W.E.B., School (84003161), Off US 69, Summit.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). DuBois Elementary ~85x85ft, flat roof original/raised gable rear addition, random-coursed native stone original, red brick 1941 addition, concrete block 1950s, south facade round-arched entry double glass doors flanked bands of four windows.
MATCH: chosen GERS f9d1b3c4-2795-4e54-8f07-2da73405bd9c score 36.0 dist 4.0m area 402m2 name=None. score36; footprint 402m2 partial vs 85x85ft, complex additions
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 12.6m at 84.3deg, v depth 43.0m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003161"; NAME='DuBois, W.E.B., School'; GERS="f9d1b3c4-2795-4e54-8f07-2da73405bd9c"
ANG=84.3; EAVE=4.2; TOTAL=6.4; W=12.6; D=43.0
WALL=[0.62, 0.54, 0.44, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.42344277,35.66816097)
FOOTPRINTS=[{'gersId': 'f9d1b3c4-2795-4e54-8f07-2da73405bd9c', 'version': 4, 'outline': [[-95.4234607, 35.6682247], [-95.423672, 35.6682331], [-95.4236784, 35.668128], [-95.4234719, 35.6681197], [-95.4234706, 35.6681406], [-95.4234186, 35.6681385], [-95.4234199, 35.6681164], [-95.4232073, 35.668108], [-95.4232027, 35.6681846], [-95.423423, 35.6681934], [-95.4234244, 35.6681715], [-95.4234638, 35.6681731], [-95.4234607, 35.6682247]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000b69e8fa19db57c09170106388d54140c70e2a711ddb57c0674d87a988d541406201028c1ddb57c05dc5e23785d541409951e2291adb57c01ba842f284d5414052746e241adb57c09e1095a185d5414029e1534a19db57c06859f78f85d5414070bec74f19db57c0ecf593d684d541406c3b12d415db57c015191d9084d541400d05c7c015db57c06d58ae1287d54140f357c85c19db57c09733805c87d541400595a76219db57c0444fcaa486d541408d02e9071adb57c0914836b286d541400b69e8fa19db57c09170106388d54140",-95.42344277,35.66816097)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 4.2m, total 6.4m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 9 front bays, 6 side bays, floor bands (1.05,3.55)
    for h0,h1 in [(1.05,3.55)]:
        for i in range(9):
            t=(i+0.5)/9
            if h0<1 and abs(t-0.5)<0.6/9: continue
            s.win(F,t,min(1.15,W/9*0.52),h0,h1)
        for i in range(6):
            t=(i+0.5)/6; s.win(Lf,t,min(1.05,D/6*0.5),h0,h1); s.win(Rt,t,min(1.05,D/6*0.5),h0,h1)
        for i in range(max(2,9-1)):
            s.win(Bk,(i+0.5)/max(2,9-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (arch_entry,steps,band)
    s.win(F,0.5,2.25,0.15,3.25,'arch')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination stories/dimensions + photo proportion; Overture height 3.1474082469940186 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
