#!/usr/bin/env python3
"""Mason, A. J., Building (85001743), Lincoln St., Tullahassee.
Evidence: Text+photo: single-story rectangular commercial, red brick east facade running bond, native stone side/rear walls, flat roof front parapet two brick pilasters ashlar bases/capitals, ashlar parapet/frieze stepped brick dentils, central entrance iron grille, display windows either side filled concrete block, seven transom lights above. Photo viewed.
MATCH: score37.7 dist2.3m area85m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 12.5x6.7m at centre (0.0,0.0), front E, eave 5.6m total 6.4m.
Gaps: filled display windows shown as storefront openings; sign lettering omitted. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001743"; NAME='Mason, A. J., Building'; GERS="189da1d2-af3c-4bef-b184-2d0aae969870"
ANG=0; EAVE=5.6; TOTAL=6.4; W=12.5; D=6.7; CU=0.0; CV=0.0
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.438637,35.838966)
FOOTPRINTS=[{'gersId': '189da1d2-af3c-4bef-b184-2d0aae969870', 'version': 4, 'outline': [[-95.438707, 35.838997], [-95.438707, 35.838936], [-95.438568, 35.838936], [-95.438568, 35.838997], [-95.438707, 35.838997]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ae6186c613dc57c09738f24064eb4140ae6186c613dc57c0f1b73d4162eb41409e44847f11dc57c0f1b73d4162eb41409e44847f11dc57c09738f24064eb4140ae6186c613dc57c09738f24064eb4140",-95.438637,35.838966)
T,_th=uv_transform(ANG)
F=((6.25, -3.35), (6.25, 3.35)); Bk=((-6.25, 3.35), (-6.25, -3.35)); Lf=((-6.25, 3.35), (6.25, 3.35)); Rt=((6.25, -3.35), (-6.25, -3.35))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-6.25,6.25,-3.35,3.35,0,5.6)
    s.box(-6.25,6.25,-3.35,3.35,5.6,5.88,mat='roof')  # flat roof/parapet cap
    for t in (0.08, 0.92): s.win(F,t,2.0,0.35,3.1)  # storefronts
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,1.6,0.95,3.15,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.6,0.95,3.15,'rect'); s.win(Rt,t,1.6,0.95,3.15,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(6.25,6.47,-3.22,3.22,5.00,5.85,mat='trim')  # sign/frieze band, lettering not modelled
    s.band(-6.25,6.25,-3.35,3.35,5.50,5.82,mat='trim',off=0.08)
    s.steps(((6.25, -3.35), (6.25, 3.35)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: filled display windows shown as infill panels with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='trim')  # filled display window (infill panel)
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='trim')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
