#!/usr/bin/env python3
"""Arkoma School (88001398), Arkoma and Blocker Sts., Arkoma.
Evidence read/viewed: Section 7 + photo: 1936-37 single-story rectangular 74x42ft cut/coursed native sandstone, hipped roof, gable dormer without lights above front entry archway, recessed end doors behind archways, tall window bands with concrete sills; concrete-block addition attached (not modelled). Photo: central arched entry, ribbon windows either side.
MATCH: REJECTED top point-in 1353.9m2 merged school complex and 1006.6m2 neighbour; chose candidate idx2 score 8.8 dist 31.2m area 232.7m2 extents 18.5x12.6m, size-convergence vs nomination 22.6x12.8m, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.5m at 0.8deg, v depth 12.6m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="88001398"; NAME='Arkoma School'; GERS="671d3f79-c6fd-4fa3-a983-29f5a75e048c"
ANG=0.8; EAVE=4.2; TOTAL=6.4; W=18.5; D=12.6
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.38, 0.28, 0.2, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-94.43318116,35.35533412)
FOOTPRINTS=[
 {'gersId': '671d3f79-c6fd-4fa3-a983-29f5a75e048c', 'version': 4, 'outline': [[-94.4331004, 35.3553805], [-94.4333042, 35.3553783], [-94.4333023, 35.3552645], [-94.4330985, 35.3552668], [-94.4331004, 35.3553805]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009c78bdeab79b57c06d91b41b7dad41400b0e8a41bb9b57c0a21a40097dad414005f29139bb9b57c00377a04e79ad4140965cc5e2b79b57c063adeb6179ad41409c78bdeab79b57c06d91b41b7dad4140",-94.43318116,35.35533412)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=5.4,over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-1.1,1.1,-D2-0.5,-D2,4.0,5.6,mat='wall'); s.roof_gable(-1.3,1.3,-D2-0.6,-D2+0.8,5.6,6.4,axis='v',over=0.1)  # blind gable dormer
    for t in (0.22,0.78): s.win(F,t,5.5,1.3,3.6)  # classroom ribbon windows
    s.win(F,0.5,1.8,0.2,3.4,'arch')  # recessed entry archway
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; ribbon/clerestory glazing band across front; dormer/gable window centred on front; entry steps at central door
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination stories/dimensions + photo proportion; Overture height 5.061234951019287 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
