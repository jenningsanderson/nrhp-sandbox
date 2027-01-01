#!/usr/bin/env python3
"""Tradesman's National Bank Building (80003292), 101 N. Broadway St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Ten-story modified Sullivanesque/Italian Ionic, 60x90 ft, NW Main/Broadway; rusticated limestone base two floors with pilasters/lintels and belt course, seven middle floors vertically aligned grouped windows, projecting eave with floral/sunburst, dentils and exposed beams.
MATCH: chosen GERS 460bce73-f658-47b6-9258-11df9123257d v2 score 90.0 dist 0.0 m area 1097.5 m2 name=None. Footprint larger than 60x90 ft; modelled documented-size corner portion, flagged oversize.
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 27.6 x 19.0 m within footprint extents, centre offset (-0.3,1.8) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003292"; NAME="Tradesman's National Bank Building"; GERS="460bce73-f658-47b6-9258-11df9123257d"
ANG=-90; EAVE=36; TOTAL=37.5; W=27.61; D=18.96; UC=-0.34; VC=1.76
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51476983,35.46801566)
FOOTPRINTS=[
 {'gersId': '460bce73-f658-47b6-9258-11df9123257d', 'version': 2, 'outline': [[-97.5146459, 35.4679615], [-97.5146485, 35.4681947], [-97.5149163, 35.4682013], [-97.5149347, 35.4681499], [-97.5149446, 35.4678237], [-97.5146529, 35.467817], [-97.5146459, 35.4679615]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000050615bf5ef6058c0c0249529e6bb4140df1b4300f06058c08c54cecdedbb4140592b7f63f46058c0ebb82b05eebb4140d604acb0f46058c01610ff55ecbb41401e1032daf46058c098e5a1a5e1bb4140a992b712f06058c0a4c16d6de1bb414050615bf5ef6058c0c0249529e6bb4140",-97.51476983,35.46801566)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 27.6 x 19.0 m, eave 36 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(6):
        t=(i+0.5)/6
        if abs(t-0.5)>0.01 or 10>2: s.win(F,t,1.5,0.35,3.25,'rect')
        for fl in range(1,10): s.win(F,t,1.23,fl*3.60+0.55,fl*3.60+3.15,'rect')
    for i in range(5):
        t=(i+0.5)/5
        for fl in range(10): s.win(Lf,t,1.20,fl*3.60+0.55,fl*3.60+3.15,'rect'); s.win(Rt,t,1.20,fl*3.60+0.55,fl*3.60+3.15,'rect')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.20,3.60+0.55,3.60+3.15,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,6.5-0.4,6.5,mat='trim',off=0.12)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 36 m/total 37.5 m from 10 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
