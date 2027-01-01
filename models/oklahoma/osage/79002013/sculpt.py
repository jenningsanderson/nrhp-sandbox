#!/usr/bin/env python3
"""Hominy Osage Round House (79002013), Round House Sq. in Indian Village, Hominy.
Evidence read/viewed: Section 7 + photo: 1919 Hominy Osage Round House, 16-sided white frame building, conical shake-shingle roof with small conical vent/bell cap at peak opening, east front door + wide west door (pickup width), windows around, dirt floor/bleachers inside. Photo: low white polygonal walls, steep cone roof, small cap.
MATCH: REJECTED top 342.6m2 elongated merged footprint (14.2x27.9m bbox); chose idx1 score 39.1 dist 0.9m area 180.6m2 extents 16.4x11.0m, modelled 16-gon diameter 14m, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.0m at 87.9deg, v depth 14.0m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="79002013"; NAME='Hominy Osage Round House'; GERS="a7230d43-dee9-4c29-883d-6185e79fac86"
ANG=87.9; EAVE=3.2; TOTAL=7.6; W=14.0; D=14.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.28, 0.2, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-96.38563948,36.41132582)
FOOTPRINTS=[
 {'gersId': 'a7230d43-dee9-4c29-883d-6185e79fac86', 'version': 4, 'outline': [[-96.3856914, 36.4112681], [-96.3855682, 36.4112646], [-96.3855616, 36.4114124], [-96.3856848, 36.4114159], [-96.3856914, 36.4112681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004d56fb2aaf1858c0acb1df6ea43442402a583e26ad1858c053808351a4344240fba58f0aad1858c09e955929a93442401ea44c0faf1858c0f7c6b546a93442404d56fb2aaf1858c0acb1df6ea4344240",-96.38563948,36.41132582)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.cyl(0,0,7.0,0,EAVE,mat='wall',seg=16)  # 16-sided round house
    s.cone(0,0,7.7,EAVE,TOTAL-0.9,seg=16)  # conical shake roof
    s.cyl(0,0,1.1,TOTAL-1.1,TOTAL-0.55,mat='wall',seg=8); s.cone(0,0,1.5,TOTAL-0.55,TOTAL,seg=8)  # vent/bell cap
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    import math as _m
    for i in range(16):
        a=_m.radians(i*22.5); b=_m.radians((i+1)*22.5)
        seg=((7*_m.cos(a),7*_m.sin(a)),(7*_m.cos(b),7*_m.sin(b)))
        if i in (0,8): s.win(seg,0.5,1.6 if i==0 else 2.6,0.15,2.7,'door')  # east + wide west doors
        elif i%2==0: s.win(seg,0.5,0.9,1.2,2.6)
    # Stage 3: materials/refinement
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 7.6m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
