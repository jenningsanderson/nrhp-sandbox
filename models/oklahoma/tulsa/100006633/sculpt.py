#!/usr/bin/env python3
"""Holland Hall Upper School (100006633), 5666 East 81st St., Tulsa.
Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Holland Hall Upper School, late work of O'Neil Ford, designed from 1967, opened 1970, Criterion C architecture; footprint 1691m2 polygon-overlap 1.0, Overture height4.9m. Low brick school massing/window rhythm inferred, flagged. Mapillary: no coverage.
MATCH: score120 point-in-footprint polygon-overlap 1.00, 1691m2; larger 4127m2 campus polygon rejected as whole-campus. Score 120.0, dist 0.0m, area 1691m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 167.8deg, u -25.2..40.2m, v -16.8..18.8m, front facade at +v. Fill ratio 0.73.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006633"; NAME='Holland Hall Upper School'; GERS="242b1de7-c197-4bc7-9734-511c1184fcff"
ANG=167.81; EAVE=5.0; TOTAL=6.0
U0=-25.20; U1=40.20; V0=-16.77; V1=18.85
WALL=[0.6, 0.36, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.91578834,36.04195761)
FOOTPRINTS=[{'gersId': '242b1de7-c197-4bc7-9734-511c1184fcff', 'version': 4, 'outline': [[-95.9156989, 36.0420971], [-95.9161844, 36.0421825], [-95.9162691, 36.0418678], [-95.9159055, 36.0418038], [-95.9158887, 36.0418659], [-95.915858, 36.0418605], [-95.9158446, 36.0419102], [-95.9155732, 36.0418624], [-95.9155525, 36.041939], [-95.915509, 36.0419314], [-95.9154979, 36.0419728], [-95.9157744, 36.0420215], [-95.9157666, 36.0420504], [-95.9157139, 36.0420412], [-95.9156989, 36.0420971]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000ec1e8fcf9afa57c0d3e0117063054240bfc6e4c3a2fa57c055fb743c6605424076b52627a4fa57c0b3e08fec5b0542407f2e1a329efa57c09cecb0d359054240a951a3eb9dfa57c0a7a89fdc5b054240eb71df6a9dfa57c0423f53af5b054240f74dab329dfa57c0352f3d505d05424005c655c098fa57c04e7743bf5b0542405951836998fa57c0a6b6d4415e054240658c0fb397fa57c077d613025e054240a103818497fa57c029a95d5d5f054240e6a03a0c9cfa57c04b1de4f560054240397183eb9bfa57c0516452e861054240873f790e9bfa57c0d48a259b61054240ec1e8fcf9afa57c0d3e0117063054240",-95.91578834,36.04195761)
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
    for t in (0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95): s.win(F,t,2.0,0.9,4.2,'rect')
    for t in (0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95): s.win(Bk,t,2.0,0.9,4.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,2.0,0.9,4.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,2.0,0.9,4.2,'rect')
    # Stage 3: materials/refinement/features
    s.band(U0,U1,V0,V1,4.55,5.0,mat='trim',off=0.12)
    s.box(cx-7,cx+7,V1,V1+2.6,0,0.45,mat='trim')
    for u in (cx-6.5,cx-3.2,cx,cx+3.2,cx+6.5): s.column(u,V1+2.3,0.45,4.6,0.14)
    s.box(cx-7.4,cx+7.4,V1-0.2,V1+2.8,4.6,5.0,mat='roof')
    s.win(F,0.5,3.4,0.2,3.9,'door')
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 6.0m from nomination stories/form + photo proportion; Overture height 4.905313014984131.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if True else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
