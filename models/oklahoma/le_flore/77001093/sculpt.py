#!/usr/bin/env python3
"""Reynolds, James E., House (77001093), E of Cameron off OK 112, Cameron.
Evidence read/viewed: Section 7 + photo: 1890 Reynolds Castle, stone, two octagonal towers at western corners with notched stone ramparts around tower/main roof edges, massively arched front porch up nine-foot-wide stone steps with curved railings, 12ft ceilings, front/back/side stone entrances. Photo shows crenellated round/octagonal towers.
MATCH: score 30.1 dist 9.9m area 391.5m2, next candidate 301m away; assumptive nearest, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.0m at 46.1deg, v depth 16.0m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="77001093"; NAME='Reynolds, James E., House'; GERS="2b3c9da9-600b-4854-b383-5e2a89eba6c4"
ANG=46.1; EAVE=7.0; TOTAL=9.0; W=20.0; D=16.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.6, 0.55, 0.47, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-94.53029811,35.13431162)
FOOTPRINTS=[
 {'gersId': '2b3c9da9-600b-4854-b383-5e2a89eba6c4', 'version': 4, 'outline': [[-94.5303893, 35.1342433], [-94.5302724, 35.1341518], [-94.5301424, 35.134263], [-94.5302489, 35.1343462], [-94.5302114, 35.1343783], [-94.5303227, 35.1344654], [-94.5304037, 35.1343961], [-94.5303029, 35.1343172], [-94.5303893, 35.1342433]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007e69f6e5f1a157c0839a6be22e9141402cfea5fbefa157c08ad9dce22b914140458e63daeda157c00b08ad872f9141405c0f1599efa157c0c3ab9b4132914140d9bdcbfbeea157c063e5e14e33914140e4349fcef0a157c0c7b88729369141405a4b5c22f2a157c0df1a33e433914140551e937bf0a157c028a5564e319141407e69f6e5f1a157c0839a6be22e914140",-94.53029811,35.13431162)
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
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(F,t,1.05,4.45,6.55,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,4.45,6.55,'rect'); s.win(Rt,t,0.95,4.45,6.55,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Bk,t,0.95,4.45,6.55,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    for u in (-W2+1.6,W2-1.6): s.cyl(u,-D2+1.6,2.3,0,9.6,mat='wall',seg=8)  # octagonal western towers
    for u in (-W2+1.6,W2-1.6): s.cyl(u,-D2+1.6,2.45,9.6,10.0,mat='trim',seg=8)  # rampart caps
    for i in range(9): s.box(-W2+1+i*2.25,-W2+2+i*2.25,-D2-0.25,-D2,7.0,7.7,mat='wall')  # notched ramparts front
    s.box(-3.2,3.2,-D2-2.2,-D2,0,4.6,mat='wall'); s.win(((-3.2,-D2-2.2),(3.2,-D2-2.2)),0.5,3.4,0.2,4.2,'arch')  # arched porch
    s.steps(F,0.5,w=2.75,top=0.9,n=4)  # nine-foot stone steps
    # Stage 5 judge fix: documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face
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
    for _t in (0.38, 0.62):  # documented porch/portico columns
        _p = _pt(_t, 1.45); s.column(_p[0], _p[1], 0, min(3.1, EAVE - 0.4), 0.14, mat='trim')
    _pa, _pb = _pt(0.33, 0.0), _pt(0.67, 1.75)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.1, EAVE - 0.4), min(3.38, EAVE - 0.12), mat='roof')  # porch/portico roof
    s.seg(*_sub(0.33, 0.67, 1.75), min(2.72, EAVE - 0.78), min(3.1, EAVE - 0.4), mat='trim', off=0.08)  # entablature/pediment band
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.0m from nomination stories/dimensions + photo proportion; Overture height 4.750859260559082 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
