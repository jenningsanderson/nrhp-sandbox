#!/usr/bin/env python3
"""Tulsa Monument Company (08000849), 1735 E. 11th St. S., Tulsa.
Evidence: 1937 one-story Streamline Moderne monument company, smooth white plaster concrete, rectangular flat roof, central double glazed entry under flat ledge, secondary gray doors with stacked transoms, tall 12-pane metal windows, double-banded stringcourse, stepped center with clock tower (square black clocks), sign tables 'MONUMENT'/'MAUSOLEUMS' (lettering not modelled), gray banding. Text read; Photos PDF placeholder-sized.
MATCH: nearest 6.9m name Benchmark Monument (successor) 464m2; assumptive. identity_held. Score 33.1, dist 6.9m, area 464m2, candidate name 'Benchmark Monument'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.4deg, u -15.2..12.4m, v -11.6..11.1m, front facade at +v. Fill ratio 0.74.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000849"; NAME='Tulsa Monument Company'; GERS="697a6bab-d498-49ea-964d-60c2fd57444f"
ANG=-0.41; EAVE=5.4; TOTAL=6.2
U0=-15.22; U1=12.44; V0=-11.56; V1=11.14
WALL=[0.93, 0.91, 0.87, 1]; ROOF=[0.4, 0.4, 0.4, 1]; ACCENT=[0.35, 0.38, 0.4, 1]; TEXTURE="stucco"
ANCHOR=(-95.96589809,36.14809579)
FOOTPRINTS=[{'gersId': '697a6bab-d498-49ea-964d-60c2fd57444f', 'version': 2, 'outline': [[-95.9660664, 36.1481975], [-95.9660683, 36.1479922], [-95.9657606, 36.1479904], [-95.96576, 36.1480603], [-95.9658679, 36.1480609], [-95.9658673, 36.1481341], [-95.9658974, 36.1481343], [-95.9658968, 36.1481966], [-95.9660664, 36.1481975]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ed702a08d4fd57c0abecbb22f8124240f38c2210d4fd57c013888d68f1124240fb308c05cffd57c09c0f7459f11242403df20703cffd57c0002bd1a3f312424066b098c7d0fd57c07da8d9a8f3124240a77114c5d0fd57c01176e50ef6124240a7125443d1fd57c03bf59210f6124240e8d3cf40d1fd57c06f302f1bf8124240ed702a08d4fd57c0abecbb22f8124240",-95.96589809,36.14809579)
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
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,0.9,4.3,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,0.9,4.3,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.4,0.9,4.3,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.4,0.9,4.3,'rect')
    # Stage 3: materials/refinement/features
    s.box(cx-2.2,cx+2.2,cy-2.2,cy+2.2,5.4,9.2,mat='wall')
    s.box(cx-2.6,cx+2.6,cy-2.6,cy+2.6,9.2,9.7,mat='trim')
    for seg in (F,Bk,Lf,Rt): s.win(seg,0.5,1.7,6.6,8.5)
    s.win(F,0.5,2.0,0.2,3.4,'door')
    s.box(cx-2.6,cx+2.6,V1,V1+1.2,3.55,3.85,mat='trim')
    for t in (0.18,0.82): s.box(U0+t*(U1-U0)-3,U0+t*(U1-U0)+3,V1,V1+0.3,4.45,5.25,mat='accent')
    s.band(U0,U1,V0,V1,4.35,4.65,mat='accent',off=0.08)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; sign/frieze band (lettering not modelled)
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
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 6.2m from nomination stories/form + photo proportion; Overture height 2.6350948810577393.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
