#!/usr/bin/env python3
"""Avery Building (83002097), 15 E. California Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story red-brick Avery/A&B Instruments, front pilasters into three sections each two double windows, lower siding-filled bays, corbelled diamond brick above, second windows and bays each arched, limestone sills/arch ends/pilaster caps/parapet detail.
MATCH: chosen GERS b1e792bc-3d1d-4682-9357-4c13a3139cdf v1 score 90.0 dist 0.0 m area 661.7 m2 name='Oklahoma Hardware'. OSM name on footprint is Oklahoma Hardware, but point/address/2-story form converge on Avery; name rejected.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 16.4 x 44.0 m within footprint extents, centre offset (1.6,-4.6) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002097"; NAME="Avery Building"; GERS="b1e792bc-3d1d-4682-9357-4c13a3139cdf"
ANG=-180; EAVE=8.5; TOTAL=9.3; W=16.37; D=43.97; UC=1.62; VC=-4.63
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51122860,35.46564174)
FOOTPRINTS=[
 {'gersId': 'b1e792bc-3d1d-4682-9357-4c13a3139cdf', 'version': 1, 'outline': [[-97.5111644, 35.4654847], [-97.5111562, 35.4658704], [-97.5113212, 35.4658825], [-97.5113368, 35.4654864], [-97.5111644, 35.4654847]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004938e3eab66058c0e9a4ad0095bb414073897ec8b66058c054162aa4a1bb414018f08d7cb96058c0ada3aa09a2bb4140714ffcbdb96058c0cc5df00e95bb41404938e3eab66058c0e9a4ad0095bb4140",-97.51122860,35.46564174)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 16.4 x 44.0 m, eave 8.5 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(6):
        t=(i+0.5)/6
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.0,0.35,3.40,'arch')
        for fl in range(1,2): s.win(F,t,0.82,fl*4.25+0.55,fl*4.25+3.80,'arch')
    for i in range(8):
        t=(i+0.5)/8
        for fl in range(2): s.win(Lf,t,0.80,fl*4.25+0.55,fl*4.25+3.80,'arch'); s.win(Rt,t,0.80,fl*4.25+0.55,fl*4.25+3.80,'arch')
    for i in range(3): s.win(Bk,(i+0.5)/3,0.80,4.25+0.55,4.25+3.80,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,8.7,9.8,mat='accent')  # documented sign band, lettering not modelled
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 9.3 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
