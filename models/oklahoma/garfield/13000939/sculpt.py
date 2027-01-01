#!/usr/bin/env python3
"""Cherokee Terrace Apartments (13000939), , Enid.
Evidence: 1930s PWA housing: eight 1-2 story brick-veneer apartment buildings in parallel rows, hip roofs (later replacement of flat), cantilevered entrance canopies, minimal ornament. Photos viewed (complex overviews). One representative building modelled; complex flagged.
MATCH: candidate 213m2 apartment-row footprint in complex (score 34.2 tier), 8-building complex; modelled one building only, footprint_problem complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (16.8m at -88.3deg), v depth 13.0m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000939"; NAME='Cherokee Terrace Apartments'; GERS="0d8b44fb-421e-49f3-8974-a519cf2a04c3"
ANG=-88.34; EAVE=6.4; TOTAL=8.2; W=16.8; D=13.0
WALL=[0.6, 0.32, 0.24, 1]; ROOF=[0.45, 0.3, 0.22, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-97.86927, 36.3963414)
FOOTPRINTS=[{'gersId': "0d8b44fb-421e-49f3-8974-a519cf2a04c3", 'version': 5, 'outline': [[-97.8693438, 36.3964148], [-97.8693384, 36.3962637], [-97.8691989, 36.396268], [-97.8691989, 36.3964191], [-97.8693438, 36.3964148]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000be7e2d54a37758c040d35cb8bd3242400c4a873da37758c0c50bd8c4b8324240074e6cf4a07758c0c539eae8b8324240074e6cf4a07758c040016fdcbd324240be7e2d54a37758c040d35cb8bd324240",-97.86927,36.3963414)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,3.2)
    # Stage 2: openings/features
    s.win(F,0.18,1.3,1.1,2.6,'rect')
    s.win(F,0.38,1.3,1.1,2.6,'rect')
    s.win(F,0.62,1.3,1.1,2.6,'rect')
    s.win(F,0.82,1.3,1.1,2.6,'rect')
    s.win(F,0.18,1.3,3.9,5.4,'rect')
    s.win(F,0.38,1.3,3.9,5.4,'rect')
    s.win(F,0.62,1.3,3.9,5.4,'rect')
    s.win(F,0.82,1.3,3.9,5.4,'rect')
    s.win(Bk,0.18,1.3,1.1,2.6,'rect')
    s.win(Bk,0.38,1.3,1.1,2.6,'rect')
    s.win(Bk,0.62,1.3,1.1,2.6,'rect')
    s.win(Bk,0.82,1.3,1.1,2.6,'rect')
    s.win(Bk,0.18,1.3,3.9,5.4,'rect')
    s.win(Bk,0.38,1.3,3.9,5.4,'rect')
    s.win(Bk,0.62,1.3,3.9,5.4,'rect')
    s.win(Bk,0.82,1.3,3.9,5.4,'rect')
    s.win(F,0.5,1.2,0.2,2.6,'door')
    s.win(Lf,0.35,1.2,3.9,5.4,'rect')
    s.win(Lf,0.65,1.2,3.9,5.4,'rect')
    # Stage 3: materials/refinement
    s.box(-1.6,1.6,D2,D2+1.4,2.85,3.05,mat='trim')  # entrance canopy
    s.band(u0,u1,v0,v1,6.1,6.4,mat='trim',off=0.07)
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
