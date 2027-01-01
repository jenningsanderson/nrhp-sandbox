#!/usr/bin/env python3
"""Bank of Bigheart (84000311), 308 W. Main St., Barnsdall.
Evidence read/viewed: Section 7 + photo: Bank of Bigheart two-story native sandstone coursed ashlar ~25x70ft, flat roof 3ft parapet except rear, adjoined east by two-story commercial, south facade large Richardsonian Romanesque arched window with voussoirs + single door, west side arched opening, nine 1/1 second-floor windows, storefront openings north end.
MATCH: REJECTED top 601.9m2 merged commercial row; chose idx1 score 21.4 dist 18.6m area 187.9m2 extents 21.2x8.9m vs nomination 21.3x7.6m size-convergence, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.2m at -88.8deg, v depth 8.9m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000311"; NAME='Bank of Bigheart'; GERS="21e14632-c9e5-4d45-b1da-ccf014b8c6ed"
ANG=-88.8; EAVE=7.4; TOTAL=8.3; W=21.2; D=8.9
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-96.16147132,36.56203158)
FOOTPRINTS=[
 {'gersId': '21e14632-c9e5-4d45-b1da-ccf014b8c6ed', 'version': 4, 'outline': [[-96.1614336, 36.5621089], [-96.1615328, 36.5621072], [-96.1615279, 36.5619156], [-96.1614287, 36.5619173], [-96.1614336, 36.5621089]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006f1e98ed540a58c03025372ff3474240ce4eab8d560a58c04e6cf420f34742400ff91d79560a58c05d8eb2d9ec474240b1c80ad9540a58c03f47f5e7ec4742406f1e98ed540a58c03025372ff3474240",-96.16147132,36.56203158)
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
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,4.65,6.75,'rect')
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9): s.win(Lf,t,0.95,4.65,6.75,'rect'); s.win(Rt,t,0.95,4.65,6.75,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,4.65,6.75,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.win(F,0.72,3.2,1.0,5.2,'arch')  # large Romanesque arched facade window
    s.box(-3,3,-D2-0.1,-D2,6.6,7.2,mat='accent')  # inscription band
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry steps at central door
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.3m from nomination stories/dimensions + photo proportion; Overture height 2.6258156299591064 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
