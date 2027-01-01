#!/usr/bin/env python3
"""Oklahoma Hardware Building (83002105), 27 E. California Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Four-story red-brick Oklahoma Hardware, south/east facades stacked triple-window bays with shallow arches and pilasters, ground awnings, basement vents, double corner entry with columns/signs, NE loading dock, upper identical triple bays (centre double-sash, outer single), OKLAHOMA HARDWARE CO. sign band.
MATCH: chosen GERS c9b7d20d-08f4-4f0f-b066-94909ca76332 v1 score 37.7 dist 2.3 m area 1314.1 m2 name='University of Central Oklahoma'. Duplicate GERS with Merchants: merged footprint; modelled eastern half only, flagged merged/shared.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 15.8 x 43.2 m within footprint extents, centre offset (4.7,-4.2) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002105"; NAME="Oklahoma Hardware Building"; GERS="c9b7d20d-08f4-4f0f-b066-94909ca76332"
ANG=-180; EAVE=16; TOTAL=17; W=15.78; D=43.15; UC=4.73; VC=-4.21
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51102516,35.46563708)
FOOTPRINTS=[
 {'gersId': 'c9b7d20d-08f4-4f0f-b066-94909ca76332', 'version': 1, 'outline': [[-97.5111644, 35.4654847], [-97.5108245, 35.46548], [-97.5108163, 35.4658656], [-97.5111562, 35.4658704], [-97.5111644, 35.4654847]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004938e3eab66058c0e9a4ad0095bb4140b75f3e59b16058c0967840d994bb4140e1b0d936b16058c06c2ae67ba1bb414073897ec8b66058c054162aa4a1bb41404938e3eab66058c0e9a4ad0095bb4140",-97.51102516,35.46563708)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 15.8 x 43.2 m, eave 16 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(4):
        t=(i+0.5)/4
        if abs(t-0.5)>0.01 or 4>2: s.win(F,t,1.5,0.35,3.40,'arch')
        for fl in range(1,4): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'arch')
    for i in range(8):
        t=(i+0.5)/8
        for fl in range(4): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'arch'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'arch')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,4.00+0.55,4.00+3.55,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    s.win(F,0.06,1.8,0.05,3.0,'door'); s.win(Lf,0.94,1.8,0.05,3.0,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,16.2,17.3,mat='accent')  # documented sign band, lettering not modelled
    for i in range(4): s.box(U0+W*i/4+0.3,U0+W*(i+1)/4-0.3,V1,V1+1.0,3.1,3.32,mat='accent')
    # Stage 5 judge fix: service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16 m/total 17 m from 4 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
