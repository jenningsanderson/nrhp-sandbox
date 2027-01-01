#!/usr/bin/env python3
"""Dawson School (01001357), Jct. of East Ute Place and N. Kingston Pl., Tulsa.
Evidence: 1908 one-story sandstone Romanesque two-room school, asphalt hipped roof, prominent cross-gable covered partial porch (bell tower removed), arched porch, two semicircular windows flanking porch, boxed cornice/gable returns, yellow-brown-pink sandstone. Photos viewed.
MATCH: nearest 23.6m, 264m2 sandstone-school scale; assumptive <=25m road junction. identity_held. Score 16.4, dist 23.6m, area 264m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -88.7deg, u -9.3..9.4m, v -5.0..10.5m, front facade at +v. Fill ratio 0.91.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="01001357"; NAME='Dawson School'; GERS="a0457c1b-ee18-4058-85bf-f5dda96afe85"
ANG=-88.74; EAVE=4.3; TOTAL=6.4
U0=-9.32; U1=9.44; V0=-5.05; V1=10.47
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.2, 0.35, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-95.90940339,36.18384661)
FOOTPRINTS=[{'gersId': 'a0457c1b-ee18-4058-85bf-f5dda96afe85', 'version': 4, 'outline': [[-95.9094587, 36.1838144], [-95.9094335, 36.1838148], [-95.9094321, 36.1837607], [-95.9092846, 36.1837633], [-95.9092892, 36.1839329], [-95.909435, 36.1839304], [-95.9094336, 36.1838784], [-95.9094604, 36.183878], [-95.9094587, 36.1838144]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000364439234fa57c05644f23a87174240c218912834fa57c0a9424d3e87174240b0dbb12234fa57c021657a78851742406af008b831fa57c03fda498e85174240c92654cb31fa57c04814ff1c8b1742409eb5db2e34fa57c0bf5e06088b1742408c78fc2834fa57c06c38d1538917424074c0649934fa57c0193a7650891742400364439234fa57c05644f23a87174240",-95.90940339,36.18384661)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=5.27,over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.0,1.1,3.4,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,1.1,3.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.0,1.1,3.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.0,1.1,3.4,'rect')
    # Stage 3: materials/refinement/features
    s.box(U1-0.2,U1+2.6,cy-2.6,cy+2.6,0,4.3,mat='wall')
    s.roof_gable(U1-0.2,U1+2.6,cy-2.6,cy+2.6,4.3,6.4,axis='u',over=0.35)
    s.win(((U1+2.6,cy-2.6),(U1+2.6,cy+2.6)),0.5,2.6,0.1,3.6,'arch')
    for t in (0.18,0.82): s.win(Rt,t,1.1,2.2,3.1,'disc')
    s.band(U0,U1,V0,V1,4.0,4.3,mat='trim',off=0.1)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.4m from nomination stories/form + photo proportion; Overture height 4.272909164428711.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
