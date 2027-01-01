#!/usr/bin/env python3
"""Phillips 66 Station #473 (04001332), 2224 E. Admiral Blvd., Tulsa.
Evidence: Phillips 66 cottage station #473: red brick (formerly dark green paint), steep gable E-W with subordinate entrance gable north and intersecting garage gable west, orange/blue shingle remnants, tapering front chimney with roundel medallion, soldier-brick arched doorway/lintels/belt course, multi-light steel casements, 1941 west garage/service bay. Text read.
MATCH: point-in-footprint, name '473', 126m2 fits cottage+garage. Score 90.0, dist 0.0m, area 126m2, candidate name '473'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.1deg, u -9.4..7.7m, v -11.3..4.1m, front facade at +v. Fill ratio 0.48.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001332"; NAME='Phillips 66 Station #473'; GERS="8a2582fc-3a64-4390-b66e-0b7e95197446"
ANG=-0.07; EAVE=3.7; TOTAL=6.3
U0=-9.41; U1=7.66; V0=-11.28; V1=4.09
WALL=[0.58, 0.28, 0.2, 1]; ROOF=[0.72, 0.4, 0.22, 1]; ACCENT=[0.15, 0.35, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-95.95967747,36.15968797)
FOOTPRINTS=[{'gersId': '8a2582fc-3a64-4390-b66e-0b7e95197446', 'version': 2, 'outline': [[-95.9597821, 36.159725], [-95.9597823, 36.159586], [-95.9597271, 36.159586], [-95.9597269, 36.1596765], [-95.9595923, 36.1596764], [-95.9595922, 36.1597112], [-95.9596068, 36.1597112], [-95.9596068, 36.1597167], [-95.9596333, 36.1597167], [-95.9596333, 36.1597124], [-95.9597233, 36.1597125], [-95.9597233, 36.159725], [-95.9597821, 36.159725]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000051b2e6116dfd57c043ad69de71144240e671bd126dfd57c0217365506d1442406fe5362b6cfd57c0217365506d144240db25602a6cfd57c04ab8904770144240947fd2f569fd57c0b5f8b94670144240ca1f67f569fd57c00767a66a711442403bc1a3326afd57c00767a66a711442403bc1a3326afd57c00190c99871144240c3e9c9a16afd57c00190c99871144240c3e9c9a16afd57c00162b7747114424063ad461b6cfd57c096218e757114424063ad461b6cfd57c043ad69de7114424051b2e6116dfd57c043ad69de71144240",-95.95967747,36.15968797)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    UVPTS=[(-9.41,4.08),(-9.41,-11.28),(-4.45,-11.28),(-4.44,-1.27),(7.66,-1.27),(7.66,2.58),(6.35,2.58),(6.35,3.18),(3.97,3.18),(3.97,2.71),(-4.12,2.71),(-4.12,4.09)]
    s.prism(UVPTS,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.3)
    # Stage 2: openings/bay rhythm
    for t in (0.125, 0.375, 0.625, 0.875): s.win(F,t,1.6,0.9,3.1,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.6,0.9,3.1,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,1.6,0.9,3.1,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Rt,t,1.6,0.9,3.1,'rect')
    # Stage 3: materials/refinement/features
    s.roof_gable(U0,U0+(U1-U0)*0.34,V0,V1,3.7,6.3,axis='v',over=0.3)
    s.chimney(cx+(U1-U0)*0.28,V1-0.4,2.8,6.9,0.85)
    s.win(F,0.78,0.8,4.35,5.15,'disc')
    s.win(F,0.66,1.2,0.2,3.0,'door')
    s.win(F,0.18,2.7,0.15,3.25,'door')
    s.band(U0,U1,V0,V1,0.55,0.85,mat='accent',off=0.07)
    # Stage 5 judge fix: service/garage bay door with header on front; documented arched openings aligned on the front face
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.3m from nomination stories/form + photo proportion; Overture height 3.0754222869873047.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
