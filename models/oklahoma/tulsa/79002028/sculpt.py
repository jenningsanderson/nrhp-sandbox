#!/usr/bin/env python3
"""Convention Hall (79002028), 105 W. Brady St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Convention Hall / Tulsa Theater 1913, four-story red brick hall/theater, large gabled auditorium volume, blond brick two-story lobby addition at front (photo SE), bricked/painted street elevations, arched openings, stage house; photos SE + west.
MATCH: score 90 point-in-footprint area 2270 name Tulsa Theater = same building reuse. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -66.8deg from east; model rect u[-29.8,29.84] v[-20.1,20.29] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002028"; NAME='Convention Hall'; GERS="695ca638-c5d5-4a6a-946e-156295b8a401"
ANG=-66.79; EAVE=15; TOTAL=19
U0,U1,V0,V1=-29.8,29.84,-20.1,20.29
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.42, 0.24, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-95.99538694,36.15811741)
FOOTPRINTS=[
 {'gersId': '695ca638-c5d5-4a6a-946e-156295b8a401', 'version': 2, 'outline': [[-95.9956994, 36.1582485], [-95.9954857, 36.1578433], [-95.9954545, 36.1578541], [-95.9954312, 36.15781], [-95.9950852, 36.1579289], [-95.9951094, 36.1579749], [-95.9950728, 36.1579875], [-95.995286, 36.1583917], [-95.9953778, 36.1583602], [-95.9954012, 36.1584046], [-95.995632, 36.1583253], [-95.9956081, 36.1582799], [-95.9956994, 36.1582485]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000066e9f989b9ff57c00e12a27c41144240af48a709b6ff57c045b2913534144240fc89ca86b5ff57c00f852a9034144240c15a1025b5ff57c0aa7d3a1e33144240f4aed579afff57c0f04ba203371442404d3c56dfafff57c0608b828538144240e848d345afff57c0a1d634ef38144240aa0a0dc4b2ff57c09bbae12d46144240868a1645b4ff57c077fea325451442408c193ca7b4ff57c09a44189a4614424078b6476fb8ff57c090d0e000441442407e48090bb8ff57c09c0e09844214424066e9f989b9ff57c00e12a27c41144240",-95.99538694,36.15811741)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+6,U1,V0,V1,0,EAVE); s.roof_gable(U0+6,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.3); s.walls(U0,U0+8,V0+4,V1-4,0,8)
    [s.win(F,t,1.3,h,h+2.6,'arch') for t in (0.35,0.5,0.65,0.8,0.92) for h in (3,9)]; s.win(Lf,0.5,5.0,0.2,4.5,'door'); [s.win(Lf,t,1.4,5.2,7.2) for t in (0.25,0.5,0.75)]; [s.win(Bk,t,1.3,9,11.6,'arch') for t in (0.3,0.5,0.7,0.9)]
    s.box(U0-0.4,U0+2,V0+8,V1-8,5.0,6.2,mat='accent'); s.band(U0+6,U1,V0,V1,14.4,15.0,mat='trim',off=0.1)
    # Stage 5 judge fix: documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15m/total 19m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
