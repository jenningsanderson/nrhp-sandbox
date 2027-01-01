#!/usr/bin/env python3
"""Haywood Building (95001499), 307 NE 2nd, Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story brick Commercial Style c.1926/1938, flat built-up roof, 25 ft front with two storefronts and two paired second-floor windows, unadorned sides/rear few double-hung windows/doors, decorative tile/striped storefront in photo.
MATCH: chosen GERS af87188a-afcf-4692-8537-b6991183f624 v2 score 90.0 dist 0.0 m area 500.2 m2 name=None. Footprint 23 m wide vs 25 ft (7.6 m) front: merged; modelled eastern documented-width portion, flagged.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 8.2 x 27.2 m within footprint extents, centre offset (8.8,1.2) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001499"; NAME="Haywood Building"; GERS="af87188a-afcf-4692-8537-b6991183f624"
ANG=-180; EAVE=8; TOTAL=8.8; W=8.17; D=27.23; UC=8.76; VC=1.24
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.50716622,35.46986609)
FOOTPRINTS=[
 {'gersId': 'af87188a-afcf-4692-8537-b6991183f624', 'version': 2, 'outline': [[-97.5070566, 35.4697317], [-97.5070505, 35.4699755], [-97.5071369, 35.4699769], [-97.5071402, 35.4698435], [-97.5072244, 35.4698449], [-97.5072211, 35.4699767], [-97.5073018, 35.469978], [-97.5073079, 35.4697359], [-97.5070566, 35.4697317]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000248e869d736058c07eb2182b20bc4140e9baf083736058c0eb353d2828bc4140120654ee746058c00fb0fb3328bc4140295f2bfc746058c07d5ef1d423bc4140ed6e545d766058c0a0d8afe023bc4140d5157d4f766058c0e5304e3228bc4140ec0cf8a1776058c074eb353d28bc414028e08dbb776058c0ea20544e20bc4140248e869d736058c07eb2182b20bc4140",-97.50716622,35.46986609)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 8.2 x 27.2 m, eave 8 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(2):
        t=(i+0.5)/2
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(9):
        t=(i+0.5)/9
        for fl in range(2): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,6.4,7.5,mat='accent')  # documented sign band, lettering not modelled
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8 m/total 8.8 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
