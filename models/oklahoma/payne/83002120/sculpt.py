#!/usr/bin/env python3
"""Walker Building (83002120), 117 W. 7th Ave., Stillwater.
Evidence: Walker Building two-story red paver brick 32ft wide, ground floor 88ft deep, second story 100ft deep over rear passage, grocery with living quarters above, rehabilitated paint/metal front removed. Text read; group photo context.
MATCH: point-in score90 190.9m2 8x26m approx 32ft width x deep plan (second story overhangs passage) - identity_held adjacent-lot ambiguity with Selph/Hoke. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26.4m at 269.2deg, v depth 7.5m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002120"; NAME='Walker Building'; GERS="62ba74e5-7dd6-4ba9-8d9a-0139b4ae0e1e"
ANG=269.22; EAVE=7.8; TOTAL=8.6; W=26.36; D=7.45
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.05944928,36.11430407)
FOOTPRINTS=[{'gersId': '62ba74e5-7dd6-4ba9-8d9a-0139b4ae0e1e', 'version': 1, 'outline': [[-97.0594098, 36.1141857], [-97.0594078, 36.1144216], [-97.0594868, 36.1144237], [-97.0594927, 36.1141853], [-97.0594098, 36.1141857]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f603c35ecd4358c0df9513a39d0e424026885f56cd4358c05efaf25da50e4240cc22b9a1ce4358c094b1906fa50e4240733678bace4358c08c97b89f9d0e4240f603c35ecd4358c0df9513a39d0e4240",-97.05944928,36.11430407)
T,_th=uv_transform(ANG)
U0=-13.18; U1=13.18; V0=-3.73; V1=3.73; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0+D*.12,V1,0,4.4)
    s.walls(U0,U1,V0,V1,4.4,EAVE)
    s.box(U0-.22,U1+.22,V0-.22,V1+.22,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for t in (.2,.5,.8): s.win(F,t,1.9,.2,3.8,'door')
    for t in (.2,.4,.6,.8): s.win(F,t,1.0,5.3,7.2)
    for seg in (Lf,Rt):
        for t in (.3,.6): s.win(seg,t,.95,5.3,7.2)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,4.05,4.4,mat='trim',off=.09)
    s.band(U0,U1,V0,V1,7.35,7.8,mat='trim',off=.11)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.6m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
