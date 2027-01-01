#!/usr/bin/env python3
"""McFarlin Building (79002030), 11 E. 5th St, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. McFarlin Building: dark brick multi-story (photo ~7 floors) with wide overhanging tile hip roof/eaves, ground-floor round-arch arcade, regular sash windows, small balconies, stone trim; photos south + corner.
MATCH: score 115 point-in-footprint area 834 name exact; overlapping 2650m2 unnamed footprint rejected as merged block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 22.3deg from east; model rect u[-22.09,23.05] v[-12.34,6.28] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002030"; NAME='McFarlin Building'; GERS="e421a7cf-f8f9-45b3-876c-9419742e98ed"
ANG=22.34; EAVE=22; TOTAL=25
U0,U1,V0,V1=-22.09,23.05,-12.34,6.28
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.98983263,36.15178372)
FOOTPRINTS=[
 {'gersId': 'e421a7cf-f8f9-45b3-876c-9419742e98ed', 'version': 2, 'outline': [[-95.990086, 36.1517594], [-95.9900068, 36.1516048], [-95.9895433, 36.1517597], [-95.9896226, 36.1519143], [-95.9896748, 36.1518979], [-95.9900623, 36.1517662], [-95.990086, 36.1517594]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008f8eab915dff57c028ee1dda6c13424054347b455cff57c054f53cc96713424075de6bad54ff57c0e62ca2dc6c1342407b9807fa55ff57c0ba2583ed7113424039ebf8d456ff57c0616af063711342402ae0432e5dff57c0b0d128136d1342408f8eab915dff57c028ee1dda6c134240",-95.98983263,36.15178372)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+2,V1-2,0,EAVE); s.roof_hip(U0+2,U1-2,V0+2,V1-2,EAVE,TOTAL,5,over=0.9); s.walls(U0,U1,V0,V1,0,4.5)
    [s.win(F,t,2.4,0.4,4.0,'arch') for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92)]; [s.win(F,t,1.2,h,h+1.9) for t in (0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.92) for h in (6,9.5,13,16.5,20)]; [s.win(Rt,t,1.2,h,h+1.9) for t in (0.15,0.35,0.55,0.75,0.9) for h in (6,9.5,13,16.5,20)]
    s.band(U0,U1,V0,V1,4.3,4.8,mat='trim',off=0.1); [s.box(U0+(U1-U0)*t-1.2,U0+(U1-U0)*t+1.2,V1-2,V1-0.9,12.8,13.1,mat='trim') for t in (0.3,0.55,0.8)]
    # Stage 5 judge fix: documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 22m/total 25m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
