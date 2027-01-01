#!/usr/bin/env python3
"""Tribune Building (79003644), 20 E. Archer St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Tribune Building: five/six-story dark brick newspaper building, classical order with brick pilasters + paired windows, ground-floor round arches, stone cornice/belt courses, rooftop penthouse block (photo), flat roof.
MATCH: score 54.2 dist 1.3m area 787 name Tribune Lofts = reuse. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.5deg from east; model rect u[-21.6,21.61] v[-9.13,9.13] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79003644"; NAME='Tribune Building'; GERS="2a9a705b-db20-45c6-ac0a-bb26a13787ce"
ANG=23.46; EAVE=19; TOTAL=21
U0,U1,V0,V1=-21.6,21.61,-9.13,9.13
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.99222865,36.15745593)
FOOTPRINTS=[
 {'gersId': '2a9a705b-db20-45c6-ac0a-bb26a13787ce', 'version': 4, 'outline': [[-95.9919677, 36.157458], [-95.9920495, 36.1576091], [-95.9924896, 36.1574539], [-95.9924078, 36.1573027], [-95.9919677, 36.157458]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000e8c17667cff57c02d3f709527144240d7a02fbd7dff57c0a806f5882c144240b06719f384ff57c057900b7327144240e652019c83ff57c04809b07e221442400e8c17667cff57c02d3f709527144240",-95.99222865,36.15745593)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof'); s.walls((U0+U1)/2-5,(U0+U1)/2+5,(V0+V1)/2-4,(V0+V1)/2+4,EAVE,TOTAL+1)
    [s.win(F,t,2.6,0.4,4.2,'arch') for t in (0.1,0.26,0.42,0.58,0.74,0.9)]; [s.win(F,t,1.2,h,h+2.0) for t in (0.08,0.16,0.24,0.34,0.44,0.54,0.64,0.74,0.84,0.94) for h in (6,9.5,13,16.5)]; [s.win(Rt,t,1.2,h,h+2.0) for t in (0.15,0.35,0.55,0.75,0.9) for h in (6,9.5,13,16.5)]
    s.band(U0,U1,V0,V1,4.8,5.3,mat='trim',off=0.1); s.band(U0,U1,V0,V1,18.2,19.0,mat='trim',off=0.12)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19m/total 21m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
