#!/usr/bin/env python3
"""Marland Filling Station (02000970), 102 South Wood, Hominy.
Evidence read/viewed: Section 7 + photo: 1922 Marland triangular filling station, three equal 24ft sides, red brick running bond, low concrete-capped pediment centered on each facade, pent roof wrapping building ~2ft out with octagonal shingles, corbelled base, white concrete corner pilasters + belt course, MARLAND OILS sign board, each wall central entry flanked by two tall display windows with transoms.
MATCH: REJECTED top two merged footprints 339.2/255.7m2 (score 35.8/34.6, margin 1.2); chose idx3 score 24.1 dist 15.9m area 36.8m2 extents 7.2x5.1m vs triangular 24ft sides (~23m2), size-convergence identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.3m at -0.7deg, v depth 6.3m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="02000970"; NAME='Marland Filling Station'; GERS="72e3cff5-d5d9-4075-83d6-6bab30df7f10"
ANG=-0.7; EAVE=3.6; TOTAL=4.6; W=7.3; D=6.3
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.38, 0.28, 0.2, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-96.39215542,36.41536080)
FOOTPRINTS=[
 {'gersId': '72e3cff5-d5d9-4075-83d6-6bab30df7f10', 'version': 4, 'outline': [[-96.3921873, 36.4153796], [-96.392188, 36.4153334], [-96.3921076, 36.4153326], [-96.3921069, 36.4153788], [-96.3921873, 36.4153796]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000005dac298191958c079b6a2282b3542408e78b29b191958c0dff714a529354240d6a0794a181958c038fb5e9e293542404d028a47181958c0d2b9ec212b35424005dac298191958c079b6a2282b354240",-96.39215542,36.41536080)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    tri=[(-3.65,-2.1),(3.65,-2.1),(0,4.2)]  # 24ft equal sides
    s.prism(tri,0,EAVE,mat='wall',cap='roof')
    s.prism([(-4.25,-2.7),(4.25,-2.7),(0,4.95)],EAVE-0.55,EAVE-0.25,mat='roof',cap='roof')  # wrapping pent roof
    s.prism([(-3.3,-1.9),(3.3,-1.9),(0,3.8)],EAVE-0.25,TOTAL,mat='wall',cap='roof')  # parapet/pediment mass
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for seg in ((tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])):
        s.win(seg,0.5,1.2,0.2,2.9,'door')  # central entry each wall
        s.win(seg,0.18,1.3,0.9,3.0); s.win(seg,0.82,1.3,0.9,3.0)  # tall display windows + transoms
    # Stage 3: materials/refinement
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; entry steps at central door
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.6m from nomination stories/dimensions + photo proportion; Overture height 4.734166622161865 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
