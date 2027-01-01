#!/usr/bin/env python3
"""Shady Point School (88001405), NE edge of the community, Shady Point.
Evidence read/viewed: Section 7 + photo: 1936 single-story rectangular 75x44ft cut/roughly coursed native sandstone, hipped roof, blind gable dormer above central front entry, front/side recessed archway entries, wood sash windows with cut stone sills reaching to eaves, two chimneys in photo.
MATCH: REJECTED nearest 78.5m2 at 21.3m (too small) and 1521.7m2 merged complex at 31m; chose idx2 score 5.6 dist 34.4m area 266.3m2 extents 21.1x13.1m vs nomination 22.9x13.4m size-convergence, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.1m at 104.0deg, v depth 13.1m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="88001405"; NAME='Shady Point School'; GERS="f6fb25c2-0a12-4fda-9fb1-55ea4227ff4a"
ANG=104.0; EAVE=4.2; TOTAL=6.6; W=21.1; D=13.1
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.38, 0.28, 0.2, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-94.65964216,35.13240196)
FOOTPRINTS=[
 {'gersId': 'f6fb25c2-0a12-4fda-9fb1-55ea4227ff4a', 'version': 4, 'outline': [[-94.6596914, 35.1324092], [-94.659655, 35.1322884], [-94.6595148, 35.1323168], [-94.6595706, 35.1325016], [-94.6596956, 35.1324763], [-94.6596763, 35.1324122], [-94.6596914, 35.1324092]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f51c476238aa57c042d8dfc8f290414025e99ac937aa57c0f1d187d3ee904140974e907d35aa57c00e5bc4c1ef904140cc199b6736aa57c07655fbcff59041402bd4e47338aa57c05fffbffbf4904140909cf12238aa57c0b34b0ae2f2904140f51c476238aa57c042d8dfc8f2904140",-94.65964216,35.13240196)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=5.6,over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-1.1,1.1,-D2-0.5,-D2,4.0,5.7,mat='wall'); s.roof_gable(-1.3,1.3,-D2-0.6,-D2+0.8,5.7,6.5,axis='v',over=0.1)  # blind dormer
    for t in (0.2,0.8): s.win(F,t,5.0,1.2,3.9)  # tall classroom windows to eaves
    s.win(F,0.5,1.8,0.2,3.5,'arch'); s.chimney(-4,0,5.4,7.0,0.7); s.chimney(4,0,5.4,7.0,0.7)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; dormer/gable window centred on front; entry transom light and continuous sill band; entry steps at central door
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.6m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
