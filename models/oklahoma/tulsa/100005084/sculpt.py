#!/usr/bin/env python3
"""Fire Station No. 13 (100005084), 3924 Charles Page Blvd., Tulsa.
Evidence: NOT DIGITIZED at NPS (Text/Photos placeholder). Substitute web evidence: 1931/1933 Art Deco Zigzag fire station by Albert Joseph Love, now event space; footprint 12x16.3m, Overture height6.2m. Apparatus bay + stepped parapet inferred from type/style, flagged inference. Mapillary: no coverage.
MATCH: score111 point-in-footprint exact name Fire Station Number 13 191m2. Score 111.2, dist 0.0m, area 191m2, candidate name 'Fire Station Number 13'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 179.3deg, u -5.9..5.9m, v -8.1..8.1m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100005084"; NAME='Fire Station No. 13'; GERS="bdbe67e5-40b8-465d-8184-1508221250d0"
ANG=179.27; EAVE=6.2; TOTAL=7.0
U0=-5.91; U1=5.91; V0=-8.08; V1=8.08
WALL=[0.62, 0.34, 0.24, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.85, 0.78, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-96.03711698,36.14772675)
FOOTPRINTS=[{'gersId': 'bdbe67e5-40b8-465d-8184-1508221250d0', 'version': 3, 'outline': [[-96.0370501, 36.1477992], [-96.0371816, 36.1478005], [-96.0371838, 36.1476543], [-96.0370524, 36.147653], [-96.0370501, 36.1477992]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000011f461075f0258c0ff2f8d15eb124240d400ef2e610258c08eea7420eb124240393c2938610258c090ce0a56e6124240408f07115f0258c00114234be612424011f461075f0258c0ff2f8d15eb124240",-96.03711698,36.14772675)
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
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.1,3.9,5.7,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.1,3.9,5.7,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.1,3.9,5.7,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.1,3.9,5.7,'rect')
    # Stage 3: materials/refinement/features
    s.win(F,0.38,3.6,0.15,3.7,'door')
    s.win(F,0.78,1.2,0.2,2.9,'door')
    for i,hh in enumerate((6.2,7.0,7.7)):
     s.box(cx-3.6+i*1.1,cx+3.6-i*1.1,V1-0.35,V1+0.2,hh-0.55,hh,mat='wall')
    s.band(U0,U1,V0,V1,3.75,4.05,mat='trim',off=0.09)
    # Stage 5 judge fix: service/garage bay door with header on front; cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 7.0m from nomination stories/form + photo proportion; Overture height 6.234077453613281.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if True else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
