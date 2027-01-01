#!/usr/bin/env python3
"""Berryhill Building (99001423), 14-20 E. Dewey Ave., Sapulpa.
Evidence: 1910 Berryhill Building, five-story Sullivanesque masonry commercial block, flat roof, north facade base/body/cap: limestone+red-brick banded base on limestone plinth, cast-stone entablature egg-and-dart, buff brick body five bays divided by pilasters with spandrel panels/stone corner blocks/red-brick corbel pattern, wide overhanging cornice (damaged), plain red-brick sides, south fire escape, light court.
MATCH: GERS 2430123b-95db-450e-971e-94cd117a91fc v2 score 90.0 dist 0.0m area 1341.8m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']; point-in score90; footprint 47x33m may include adjoining/light-court, identity_held merged. Anchor=footprint ring vertex-mean, never NRHP point [-96.11332607199995, 35.998435726000025].
Frame: ANG 0 (u=east width 46.7m, v=north depth 32.7m), front N. Bbox centre offset (-2.60,8.46)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001423"; NAME="Berryhill Building"; GERS="2430123b-95db-450e-971e-94cd117a91fc"
ANG=0.0; EAVE=16.8; TOTAL=17.6; W=46.7; D=32.7; CX=-2.599; CY=8.464
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.6, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.11324759,35.99827893)
FOOTPRINTS=[{'gersId': '2430123b-95db-450e-971e-94cd117a91fc', 'version': 2, 'outline': [[-96.113182, 35.9982505], [-96.1130171, 35.9982552], [-96.1130281, 35.9985033], [-96.1135358, 35.9984887], [-96.113524, 35.9982199], [-96.1133097, 35.9982261], [-96.1133089, 35.9982077], [-96.113227, 35.9982101], [-96.1132278, 35.9982274], [-96.1131811, 35.9982288], [-96.113182, 35.9982505]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000bc1fb75f3e0758c09a5b21acc6ff4140e11813ac3b0758c0ee878ed3c6ff4140db4136da3b0758c05b39c5f4ceff414036fba82b440758c079f64b7aceff4140e9d32afa430758c0b35b70abc5ff414074f45377400758c0bec172dfc5ff414021f6f873400758c0c50e1945c5ff41408c81751c3f0758c0b9043b59c5ff4140e07fd01f3f0758c04d7c5aeac5ff41409fc1f05b3e0758c071f618f6c5ff4140bc1fb75f3e0758c09a5b21acc6ff4140",-96.11324759,35.99827893)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((-W2,D2),(W2,D2)); Bk=((-W2,-D2),(W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.15,mat='roof')
    # Stage 2: openings/bay rhythm (5 bays x 5 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(5):
            for i in range(5): s.win(F,(i+0.5)/5,1.15,0.55+fl*3.36,2.81+fl*3.36)
    for fl in range(5):
            for i in range(5): s.win(Bk,(i+0.5)/5,1.05,0.6+fl*3.36,2.76+fl*3.36)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    for fl in range(4):
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(F,t,2.6,4.6+fl*3.05,7.0+fl*3.05)
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,3.6,0.35,3.5)
    s.win(F,0.5,2.4,0.2,3.6,'door')
    for t in (0.05,0.23,0.41,0.59,0.77,0.95): s.box(-W2+t*W-0.4,-W2+t*W+0.4,D2-0.05,D2+0.3,3.9,16.4,mat='trim')
    s.band(-W2,W2,-D2,D2,3.85,4.35,mat='trim',off=0.14); s.band(-W2,W2,-D2,D2,16.35,17.05,mat='accent',off=0.22)
    for fl in range(4): s.box(-6,6,-D2-1.1,-D2-0.15,4.2+fl*3.05,4.35+fl*3.05,mat='accent')  # south fire-escape balconies
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16.8m/total 17.6m from nomination form/story count + photo proportion; Overture height 13.885299682617188 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
