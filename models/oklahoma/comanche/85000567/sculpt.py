#!/usr/bin/env python3
"""Methodist Episcopal Church, South (85000567), 702 D Ave., Lawton.
Evidence: Methodist Episcopal Church South / Centenary 1922-24 Greek Revival buff brick, half-basement+two stories, monumental two-story Ionic portico, pediment dentils+wheel window raised keystones, broad 12-step entrance, T plan broad north front, low-pitched composition roof two chimneys, masonry gable parapets limestone coping round windows, limestone cornice/architrave, three entry doors pilasters, two-story stained sanctuary windows between pilasters, later two-story classroom addition. Section 7 read; Photos viewed.
MATCH: score 34.1 at 5.9m, 2535.1m2 T-plan+addition merged, margin 28.9 over First Christian footprint across street (rejected, that is 85000566); identity confident-ish, complex flag. Chosen GERS 272bb1f7-4a3e-49d9-953f-2d5a4df5451c v4, score 34.1, dist 5.9m, area 2535.1m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.39890257727274, 34.603700059090905), never NRHP point [-98.39875135999995, 34.60391483300003].
Frame: u width 81.3m at -177.7deg, v depth 39.27m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000567"; NAME='Methodist Episcopal Church, South'; GERS="272bb1f7-4a3e-49d9-953f-2d5a4df5451c"
ANG=-177.68; EAVE=9.2; TOTAL=11.8; W=81.3; D=39.27
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.4, 0.38, 0.38, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-98.39890257727274, 34.603700059090905)
FOOTPRINTS=[{'gersId': '272bb1f7-4a3e-49d9-953f-2d5a4df5451c', 'version': 4, 'outline': [[-98.3994103, 34.6036219], [-98.3992603, 34.6036269], [-98.3992543, 34.6035057], [-98.3988687, 34.6035187], [-98.3988726, 34.603598], [-98.3987977, 34.6036005], [-98.3987929, 34.6035057], [-98.3985171, 34.603515], [-98.3985214, 34.6035999], [-98.3985696, 34.6035983], [-98.3985789, 34.6037867], [-98.3985495, 34.6037877], [-98.3985519, 34.6038362], [-98.3986027, 34.6038345], [-98.3986044, 34.6038675], [-98.3987383, 34.603863], [-98.3987377, 34.603852], [-98.3992706, 34.6038341], [-98.3992711, 34.6038451], [-98.3993408, 34.6038428], [-98.3993328, 34.6036819], [-98.3994131, 34.6036792], [-98.3994103, 34.6036219]]}]
PRISM=[(40.65, 4.51), (26.89, 4.51), (26.89, 17.92), (-8.47, 17.92), (-8.47, 9.14), (-15.34, 9.14), (-15.36, 19.63), (-40.65, 19.63), (-40.63, 10.24), (-36.21, 10.23), (-36.21, -10.61), (-38.9, -10.61), (-38.9, -15.98), (-34.24, -15.98), (-34.23, -19.63), (-21.95, -19.63), (-21.96, -18.41), (26.91, -18.41), (26.9, -19.63), (33.3, -19.63), (33.28, -1.83), (40.65, -1.83)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000e00b38f08f9958c01fd37f7b434d4140d5c5127b8d9958c0313e71a5434d41406452e8618d9958c08c39beac3f4d414079799510879958c02183cb19404d41405011f120879958c02bf702b3424d414015cec9e6859958c0b4acfbc7424d414021d8a7d2859958c08c39beac3f4d414065d9dd4d819958c09ed2c1fa3f4d414065f0e65f819958c0372ff3c2424d4140824b112a829958c0ea3587b5424d41400b181351829958c04021f1e1484d41409415c3d5819958c0109d54ea484d41408e10d4df819958c00a922d814a4d41403a26e6b4829958c027d9ea724a4d4140ab8207bc829958c003cfbd874b4d4140698aa5ed849958c0d921fe614b4d4140aa4b21eb849958c0e6cfb7054b4d4140465046a68d9958c0d4da8f6f4a4d41403b2f5fa88d9958c0c82cd6cb4a4d414058fdb6cc8e9958c069f68ab84a4d4140160e29ab8e9958c0f4d7d072454d41400486f6fb8f9958c042a32a5c454d4140e00b38f08f9958c01fd37f7b434d4140",-98.39890257727274,34.603700059090905)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=6.185,2.241
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(3): s.win(F,(i+1)/(3+1),1.4,2.4,7.8,'arch')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.4,2.4,7.8,'arch'); s.win(Rt,(i+1)/(6+1),1.4,2.4,7.8,'arch')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-W*0.30,W*0.30,D2,D2+3.2,9.2,9.7,mat='trim'); s.pyramid(0,D2+1.6,W*0.32,1.9,9.7,11.9)
    for i in range(4): s.column(-W*0.24+i*W*0.16,D2+2.8,1.2,9.2,0.42,mat='trim')
    s.win(F,0.5,2.0,8.0,10.2,'disc')
    for t in (0.38,0.5,0.62): s.win(F,t,1.5,1.2,4.4,'door')
    s.steps(F,0.5,w=W*0.55,top=1.2,n=6)
    s.chimney(-W*0.2,-D*0.2,10.2,12.6,0.85); s.chimney(W*0.2,-D*0.2,10.2,12.6,0.85)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 11.8m from nomination form, story count and photo proportion; Overture height 6.149005889892578 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
