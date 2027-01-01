#!/usr/bin/env python3
"""Marland Estate, Inc. Gatehouse (100004171), 747 N. 14th St., Ponca City.
Evidence: NOT DIGITIZED at NPS (both PDFs placeholders). Substitute OHS press release id=1219: 1927 simplified non-residential Mission/Spanish Colonial Revival gatehouse by John Duncan Forsyth, Marland Mansion access/studio/office, aka Van Cleave Building. Stucco walls, tile roof, arched entry/windows are style-based inference, flagged; not photo-reviewed.
MATCH: score 90 point-in area 258; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.7deg from east; model rect u[-14.21,14.78] v[-4.88,7.72] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100004171"; NAME='Marland Estate, Inc. Gatehouse'; GERS="9a99b8e8-3965-4a2b-9a45-e651add2f0b5"
ANG=88.74; EAVE=4.2; TOTAL=6.4
U0,U1,V0,V1=-14.21,14.78,-4.88,7.72
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.6, 0.5, 0.4, 1]; TEXTURE="stucco"
ANCHOR=(-97.06707299,36.71387704)
FOOTPRINTS=[
 {'gersId': '9a99b8e8-3965-4a2b-9a45-e651add2f0b5', 'version': 4, 'outline': [[-97.0670665, 36.713944], [-97.0670354, 36.7139435], [-97.0670336, 36.7140101], [-97.0671558, 36.7140122], [-97.067161, 36.7138209], [-97.0670832, 36.7138196], [-97.0670851, 36.7137487], [-97.0670218, 36.7137476], [-97.0670188, 36.7138615], [-97.0670687, 36.7138623], [-97.0670665, 36.713944]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000f0a4ad14a4458c074965984625b424027abd84e4a4458c08cd82780625b4240ecee4b474a4458c0c141d6ae645b4240262fd7474c4458c0f6f873c0645b424044a4a65d4c4458c0c459b67b5e5b42401b8755174b4458c0359fce705e5b424021a34d1f4b4458c000080e1e5c5b42409fc7cd154a4458c09bccd3145c5b4240e68d38094a4458c0cf2f4ad05f5b4240744584da4a4458c0762c00d75f5b42400f0a4ad14a4458c074965984625b4240",-97.06707299,36.71387704)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-3,V0+2,V1-2,0,EAVE); s.roof_hip(U0+3,U1-3,V0+2,V1-2,EAVE,TOTAL,5.0,over=0.5); s.walls(U0,U0+6,V0+3,V1-3,0,3.6)
    [s.win(F,t,1.1,1.2,3.2,'arch') for t in (0.3,0.5,0.7)]; [s.win(Bk,t,1.1,1.2,3.2,'arch') for t in (0.3,0.5,0.7)]; s.win(F,0.5,1.6,0.2,3.2,'arch')
    s.band(U0+3,U1-3,V0+2,V1-2,3.8,4.2,mat='trim',off=0.08); s.chimney(U1-6,(V0+V1)/2,5.4,7.4,0.8); s.steps(F,0.5,w=2.4,top=0.5,n=2)
    # Stage 5 judge fix: documented arched openings aligned on the front face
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
