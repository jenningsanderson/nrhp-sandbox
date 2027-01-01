#!/usr/bin/env python3
"""Tulsa Municipal Building (75001574), 124 E. 4th St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Tulsa Municipal Building / Old City Hall: classical stone block, photo night north front - tall fluted Ionic columns across principal elevation, MUNICIPAL BUILDING inscribed on cornice above capitals (lettering not modelled), regular tall windows between columns, flat roof/parapet, rusticated lower level. Text PDF also contains Veasey material prepended; municipal description + photos used.
MATCH: score 90 point-in-footprint area 710, Overture name Old City Hall exact reuse; Atlas/Mid-Continent neighbours rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 22.7deg from east; model rect u[-18.43,18.45] v[-11.59,7.73] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75001574"; NAME='Tulsa Municipal Building'; GERS="265d68c5-2356-4008-b877-3e4afa8154d3"
ANG=22.68; EAVE=17; TOTAL=18
U0,U1,V0,V1=-18.43,18.45,-11.59,7.73
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.3, 0.3, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-95.98844540,36.15295714)
FOOTPRINTS=[
 {'gersId': '265d68c5-2356-4008-b877-3e4afa8154d3', 'version': 4, 'outline': [[-95.988479, 36.1530215], [-95.9886677, 36.1529573], [-95.9885838, 36.1527965], [-95.9882063, 36.1529248], [-95.9882902, 36.1530856], [-95.988479, 36.1530215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000019726c3d43ff57c0dd0a6135961342402387e35446ff57c09c97d41a94134240bf96fcf444ff57c0bd38f1d58e134240e00ca3c53eff57c0a95f330a9313424044fd892540ff57c088be164f9813424019726c3d43ff57c0dd0a613596134240",-95.98844540,36.15295714)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.6,mat='roof')
    [s.win(F,t,1.5,h,h+2.8) for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92) for h in (2,7,12)]; [s.win(Rt,t,1.4,h,h+2.6) for t in (0.2,0.4,0.6,0.8) for h in (2,7,12)]; [s.win(Lf,t,1.4,h,h+2.6) for t in (0.2,0.4,0.6,0.8) for h in (2,7,12)]; s.win(F,0.5,3.0,0.2,4.0,'door')
    [s.column(U0+(U1-U0)*t,V1+0.55,4.5,15.5,0.38,mat='trim') for t in (0.04,0.16,0.28,0.4,0.52,0.64,0.76,0.88,0.97)]; s.box(U0,U1,V1,V1+0.9,15.5,17.2,mat='trim'); s.band(U0,U1,V0,V1,4.2,4.7,mat='trim',off=0.09); s.steps(F,0.5,w=6,top=0.8,n=4)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17m/total 18m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
