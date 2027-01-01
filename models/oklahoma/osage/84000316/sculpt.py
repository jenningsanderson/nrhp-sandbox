#!/usr/bin/env python3
"""Bank of Hominy (84000316), 102 W. Main St., Hominy.
Evidence read/viewed: Section 7 + photo: Bank of Hominy 1906 two-story native sandstone coursed ashlar flat roof 2ft parapet ~25x40ft, adjoined west/south two-story commercial, north facade large display window + entry, transom with 32 small lights, second floor paired + single 1/1, east side seven second-story 1/1, cutaway entry, 'Bank of Hominy' inscription between floors, cornice brackets.
MATCH: score 35.7 dist 4.3m but 917.1m2 extents 39.3x23.6m merged block; modelled nomination block 12.2x7.6m only, footprintProblem merged, identity_held placement. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.2m at 89.0deg, v depth 7.6m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000316"; NAME='Bank of Hominy'; GERS="4e6945b5-5dac-4caa-881c-95fea405af2a"
ANG=89.0; EAVE=7.4; TOTAL=8.0; W=12.2; D=7.6
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-96.39436277,36.41523843)
FOOTPRINTS=[
 {'gersId': '4e6945b5-5dac-4caa-881c-95fea405af2a', 'version': 1, 'outline': [[-96.3942283, 36.4154014], [-96.394492, 36.4154019], [-96.3944957, 36.4151295], [-96.394496, 36.4150501], [-96.3942363, 36.4150463], [-96.3942283, 36.4154014]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000017ea55093b1958c037db81df2b35424027a25f5b3f1958c01f99b3e32b354240687ae46a3f1958c06b0da5f622354240c899266c3f1958c0ccd9965c2035424059d9e32a3b1958c0b469b63c2035424017ea55093b1958c037db81df2b354240",-96.39436277,36.41523843)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.3,EAVE,mat='roof')  # flat roof
    s.band(-W2,W2,-D2,D2,EAVE-0.15,TOTAL,mat='wall',off=0.1)  # parapet
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,4.65,6.75,'rect')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(Lf,t,0.95,4.65,6.75,'rect'); s.win(Rt,t,0.95,4.65,6.75,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,4.65,6.75,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-2.6,2.6,-D2-0.1,-D2,3.7,4.3,mat='accent')  # Bank of Hominy inscription band
    s.brackets(F,7.3,n=7)  # cornice brackets
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.0m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
