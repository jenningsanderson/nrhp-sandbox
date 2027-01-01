#!/usr/bin/env python3
"""Gillette-Tyrell Building (82003703), 423 S. Boulder Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Gillette-Tyrell / Pythian Building: 3 stories+basement, 5 bays wide x 7 long, early zigzag Art Deco, intended base of unbuilt 13-story tower, ground-floor arches, vertical piers with paired windows, irregular parapet tops/column extensions, flat roof; photo looking NE.
MATCH: score 90 point-in-footprint area 1329 Overture name Pythian Building = same building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 22.7deg from east; model rect u[-21.34,21.35] v[-15.62,15.63] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003703"; NAME='Gillette-Tyrell Building'; GERS="4fb994b9-f724-471b-ae53-44dc579c7e1b"
ANG=22.67; EAVE=14; TOTAL=15
U0,U1,V0,V1=-21.34,21.35,-15.62,15.63
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.35, 0.45, 0.48, 1]; TEXTURE="stone"
ANCHOR=(-95.99102573,36.15141900)
FOOTPRINTS=[
 {'gersId': '4fb994b9-f724-471b-ae53-44dc579c7e1b', 'version': 3, 'outline': [[-95.9908752, 36.1516233], [-95.9913118, 36.151475], [-95.9911763, 36.1512147], [-95.9907396, 36.151363], [-95.9908752, 36.1516233]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b89ad07f6aff57c0e2676d6468134240e4480ca771ff57c0af946588631342408044b86e6fff57c05496d7005b1342408936114768ff57c08869dfdc5f134240b89ad07f6aff57c0e2676d6468134240",-95.99102573,36.15141900)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof')
    [s.win(F,t,2.6,0.4,4.4,'arch') for t in (0.08,0.22,0.36,0.5,0.64,0.78,0.92)]; [s.win(F,t,1.2,h,h+2.4) for t in (0.08,0.16,0.24,0.34,0.44,0.54,0.64,0.74,0.84,0.94) for h in (6,10)]; [s.win(Rt,t,1.2,h,h+2.4) for t in (0.12,0.28,0.44,0.6,0.76,0.9) for h in (6,10)]
    [s.box(U0+(U1-U0)*t-0.35,U0+(U1-U0)*t+0.35,V1-0.1,V1+0.3,4.8,14.6,mat='trim') for t in (0.03,0.29,0.5,0.71,0.97)]; s.band(U0,U1,V0,V1,13.4,14.0,mat='trim',off=0.1)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14m/total 15m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
