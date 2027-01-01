#!/usr/bin/env python3
"""First National Bank and Masonic Lodge (84003393), 301 N. Main St., Fairfax.
Evidence read/viewed: Section 7 + photo: First National Bank and Masonic Lodge 50x140ft two-story red brick running bond ashlar trim, flat roof decorative ashlar/brick parapet east/south, two internal rear brick chimneys, east first-story large fixed windows (56/145 panes), flat ashlar arches over south/east openings, second story paired 1/1, corner cutaway entrance two round arches on Tuscan column + square piers, awnings in photo.
MATCH: score 16.6 dist 23.4m area 245.8m2 extents 22.4x16.3m vs nomination 42.7x15.2m: split footprint (one section), identity_held, modelled footprint section only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.4m at -89.8deg, v depth 16.3m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003393"; NAME='First National Bank and Masonic Lodge'; GERS="eb28f076-af48-4b01-9e9c-f0acfc9503ff"
ANG=-89.8; EAVE=7.6; TOTAL=8.6; W=22.4; D=16.3
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-96.70486329,36.57120971)
FOOTPRINTS=[
 {'gersId': 'eb28f076-af48-4b01-9e9c-f0acfc9503ff', 'version': 4, 'outline': [[-96.70487, 36.571219], [-96.704767, 36.571219], [-96.704768, 36.571304], [-96.70495, 36.571304], [-96.704949, 36.571101], [-96.704869, 36.571102], [-96.70487, 36.571219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009e7b0f971c2d58c04aed45b41d49424034130ce71a2d58c04aed45b41d4942401cd13deb1a2d58c078094e7d204942402cd49ae61d2d58c078094e7d20494240441669e21d2d58c040db6ad619494240b6bddd921c2d58c01157cede194942409e7b0f971c2d58c04aed45b41d494240",-96.70486329,36.57120971)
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
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,4.75,6.85,'rect')
    for t in (0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889): s.win(Lf,t,0.95,4.75,6.85,'rect'); s.win(Rt,t,0.95,4.75,6.85,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,4.75,6.85,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.win(F,0.05,2.6,0.3,4.0,'arch')  # corner cutaway entrance approx
    s.chimney(-6,D2-1.5,7.6,9.4,0.8); s.chimney(6,D2-1.5,7.6,9.4,0.8)  # rear chimneys
    for t in (0.3,0.55,0.8): s.box(-W2+t*W-2.2,-W2+t*W+2.2,-D2-1.1,-D2,3.1,3.3,mat='accent')  # storefront awnings
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
