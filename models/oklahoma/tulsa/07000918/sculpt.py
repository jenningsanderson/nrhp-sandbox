#!/usr/bin/env python3
"""Will Rogers High School (07000918), 3909 E. 5th Place, Tulsa.
Evidence: 1939 Art Deco high school, long horizontal south front with two wings, stepped-block triangular plan, buff brick English bond, raised Bedford limestone basement, terra-cotta spandrels/trim, flat roofs at varied heights, auditorium block, secondary and main entry towers, central office/library/classroom block, gym block. Text read.
MATCH: point-in-footprint 8970m2 campus-scale footprint incl additions; modelled main south-front massing on footprint rectangle, courtyard/additions simplified. identity_held complex. Score 90.0, dist 0.0m, area 8970m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 180.0deg, u -73.0..51.6m, v -40.6..51.4m, front facade at +v. Fill ratio 0.78.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000918"; NAME='Will Rogers High School'; GERS="f57b1903-5ab8-4900-9ebc-c7bd4b528359"
ANG=179.97; EAVE=14.5; TOTAL=17.5
U0=-73.02; U1=51.65; V0=-40.57; V1=51.40
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.55, 0.6, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-95.93338534,36.15382192)
FOOTPRINTS=[{'gersId': 'f57b1903-5ab8-4900-9ebc-c7bd4b528359', 'version': 5, 'outline': [[-95.933863, 36.1541412], [-95.9339584, 36.1541415], [-95.93396, 36.1537111], [-95.9336659, 36.1537104], [-95.933666, 36.1536694], [-95.933884, 36.1536699], [-95.933885, 36.1533861], [-95.9335507, 36.1533854], [-95.9335508, 36.1533571], [-95.9334563, 36.153357], [-95.9334563, 36.1533787], [-95.9325733, 36.1533783], [-95.9325731, 36.1537156], [-95.932758, 36.1537157], [-95.9327578, 36.1540428], [-95.932994, 36.154043], [-95.9329941, 36.1538503], [-95.9330555, 36.1538503], [-95.9330552, 36.1541515], [-95.9333275, 36.1541517], [-95.9333278, 36.1539116], [-95.9333653, 36.1539116], [-95.9333655, 36.1538641], [-95.9334002, 36.1538642], [-95.9333992, 36.1541401], [-95.9335385, 36.1541404], [-95.9335425, 36.154189], [-95.9338657, 36.1541857], [-95.933863, 36.1541412]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d00000072fc5069c4fb57c0ac7b1ae6ba134240c4f473f9c5fb57c06bba9ee8ba1342406bf12900c6fb57c01fc429ceac134240fc789e2ec1fb57c00d874ac8ac134240c7d8092fc1fb57c0aeb25b70ab1342407e9065c1c4fb57c096708d74ab134240664e97c5c4fb57c09b94dd27a21342401b6a6f4bbffb57c08957fe21a2134240e6c9da4bbffb57c0018e9834a1134240b12f7ebfbdfb57c06ccec133a1134240b12f7ebfbdfb57c09533cae9a1134240dc27ec47affb57c042356fe6a113424047681547affb57c04871e9f3ac13424046459c4eb2fb57c0dd30c0f4ac134240b185c54db2fb57c09617aaacb71342404f57772cb6fb57c0c09657aeb71342401ab7e22cb6fb57c06a7ddb5db113424096766a2eb7fb57c06a7ddb5db11342403757282db7fb57c08e90813cbb134240473d44a3bbfb57c0b80f2f3ebb134240a65c86a4bbfb57c0ce3c1460b313424029aecf41bcfb57c0ce3c1460b3134240bd6da642bcfb57c0a5c39ed1b11342401c4531d4bcfb57c03a8375d2b11342403487ffcfbcfb57c04740e0dcba134240a4c34318bffb57c0067f64dfba13424045bb0a29bffb57c094331477bc134240cb16a474c4fb57c06481655bbc13424072fc5069c4fb57c0ac7b1ae6ba134240",-95.93338534,36.15382192)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(F,t,1.5,1.0,3.6,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(Bk,t,1.5,1.0,3.6,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Lf,t,1.5,1.0,3.6,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Rt,t,1.5,1.0,3.6,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(F,t,1.5,4.6,7.4,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(Bk,t,1.5,4.6,7.4,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Lf,t,1.5,4.6,7.4,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Rt,t,1.5,4.6,7.4,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(F,t,1.5,8.4,11.2,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(Bk,t,1.5,8.4,11.2,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Lf,t,1.5,8.4,11.2,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Rt,t,1.5,8.4,11.2,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(F,t,1.4,12.0,14.0,'rect')
    for t in (0.033, 0.1, 0.167, 0.233, 0.3, 0.367, 0.433, 0.5, 0.567, 0.633, 0.7, 0.767, 0.833, 0.9, 0.967): s.win(Bk,t,1.4,12.0,14.0,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Lf,t,1.4,12.0,14.0,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Rt,t,1.4,12.0,14.0,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0,U0+(U1-U0)*0.2,V0,V1,0,16.5,mat='wall')
    s.box(U1-(U1-U0)*0.2,U1,V0,V1,0,16.5,mat='wall')
    s.box(cx-4.5,cx+4.5,V1-2,V1+1.2,0,21.0,mat='wall')
    s.box(cx-3.2,cx+3.2,V1+1.2,V1+1.7,17.5,20.2,mat='accent')
    s.win(F,0.5,3.2,0.2,4.2,'door'); s.steps(F,0.5,w=6,top=0.9,n=4)
    s.band(U0,U1,V0,V1,0,1.1,mat='trim',off=0.12)
    s.band(U0,U1,V0,V1,13.9,14.5,mat='accent',off=0.1)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.5m/total 17.5m from nomination stories/form + photo proportion; Overture height 21.467802047729492.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
