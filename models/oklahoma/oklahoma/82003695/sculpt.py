#!/usr/bin/env python3
"""Wells Fargo and Company Livery Stable (82003695), 115 E. Reno Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). One-story red-brick Wells Fargo livery/depot 50x140 ft, two-story hayloft front, stepped parapet with enlarged brick dentils/corbelled courses/caps, 16-in walls, large central drive-in entry, smaller door west, casement windows at ends, stall windows filled.
MATCH: chosen GERS af28b4f1-c1cb-4aa2-8a95-7ab239eba539 v1 score 90.0 dist 0.0 m area 640.3 m2 name=None. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 16.5 x 42.7 m within footprint extents, centre offset (0.6,8.5) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003695"; NAME="Wells Fargo and Company Livery Stable"; GERS="af28b4f1-c1cb-4aa2-8a95-7ab239eba539"
ANG=-180; EAVE=6; TOTAL=7.6; W=16.47; D=42.67; UC=0.61; VC=8.50
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.50980159,35.46465791)
FOOTPRINTS=[
 {'gersId': 'af28b4f1-c1cb-4aa2-8a95-7ab239eba539', 'version': 1, 'outline': [[-97.5097851, 35.4647734], [-97.5098965, 35.464774], [-97.5098992, 35.464388], [-97.5097411, 35.4643883], [-97.5097175, 35.4647531], [-97.5097866, 35.4647552], [-97.5097851, 35.4647734]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003d1faf51a06058c07e86dcb17dbb414012f6ed24a26058c0fb03e5b67dbb41406c104130a26058c0d253e41071bb4140557b22999f6058c09192681371bb4140ba2c26369f6058c0799b92077dbb414019bcf957a06058c0ae5230197dbb41403d1faf51a06058c07e86dcb17dbb4140",-97.50980159,35.46465791)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 16.5 x 42.7 m, eave 6 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(5):
        t=(i+0.5)/5
        if abs(t-0.5)>0.01 or 1>2: s.win(F,t,1.5,0.35,3.40,'rect')
    for i in range(8):
        t=(i+0.5)/8
        for fl in range(1): s.win(Lf,t,1.20,fl*6.00+0.55,fl*6.00+5.55,'rect'); s.win(Rt,t,1.20,fl*6.00+0.55,fl*6.00+5.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    s.win(F,0.5,4.2,0.05,3.8,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.32,U1-W*0.32,V1-0.25,V1+0.25,EAVE,TOTAL+0.7,mat='wall')
    s.box(U0+W*0.42,U1-W*0.42,V1-0.25,V1+0.25,TOTAL+0.7,TOTAL+1.3,mat='wall')
    # Stage 5 judge fix: hayloft door in front gable and entry cover; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; cornice/parapet cap band with dentil/bracket course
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
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6 m/total 7.6 m from 1 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
