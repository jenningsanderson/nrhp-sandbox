#!/usr/bin/env python3
"""Ponca City Milling Company Elevator (100004172), 114 W. Central Ave., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded aerial/photos), Section 7 read. L-shaped Ponca City Milling complex: 1-story Neo-Classical office flat roof concrete post/beam red brick infill cast stone parapet 7 concrete columns north facade; 6-story flour mill flat roof concrete frame red brick; engine room; concrete grain elevator taller than mill rectangular headhouse; cylindrical concrete bins 4+22, second headhouse.
MATCH: identity_held complex/fragment: chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south bins/elevator and cand2 merged rejected as fragments; silos/headhouse modelled at south end of frame, full bin field not in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.3deg from east; model rect u[-16.92,16.92] v[-10.41,10.41] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100004172"; NAME='Ponca City Milling Company Elevator'; GERS="3b8f44ad-bd58-4659-96a7-f9f603a3d461"
ANG=88.32; EAVE=19.0; TOTAL=23.0
U0,U1,V0,V1=-16.92,16.92,-10.41,10.41
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.42, 0.42, 0.43, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.08486637,36.70288185)
FOOTPRINTS=[
 {'gersId': '3b8f44ad-bd58-4659-96a7-f9f603a3d461', 'version': 4, 'outline': [[-97.0849885, 36.7027316], [-97.0847553, 36.7027262], [-97.0847443, 36.7030321], [-97.0849774, 36.7030375], [-97.0849885, 36.7027316]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004f029b73704558c0d1eeeb1bf3594240696a7ea16c4558c06c859feef25942406f415b736c4558c0e4c4b2f4fc5942408b790c45704558c0492eff21fd5942404f029b73704558c0d1eeeb1bf3594240",-97.08486637,36.70288185)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(2,14,V0+2,V1-2,0,EAVE); s.box(2,14,V0+2,V1-2,EAVE,EAVE+0.5,mat='roof'); s.walls(14,U1,V0+3,V1-3,0,4.2); s.box(14,U1,V0+3,V1-3,4.2,4.6,mat='trim'); s.walls(-6,2,V0+5,V1-5,0,23.0,mat='trim'); [s.cyl(u,v,2.6,0,16.0,mat='trim') for u in (-13,-8) for v in (-6,0,6)]
    [s.win(F,t,1.4,h,h+2.2) for t in (0.55,0.68,0.81,0.94) for h in (2,5.5,9,12.5,16)]; [s.win(Bk,t,1.4,h,h+2.2) for t in (0.55,0.68,0.81,0.94) for h in (2,5.5,9,12.5,16)]; [s.win(Lf,t,1.6,0.8,3.4) for t in (0.2,0.4,0.6,0.8)]
    [s.column(U1-0.4,V0+4+i*2.2,0,4.2,0.24,mat='trim') for i in range(7)]; s.band(2,14,V0+2,V1-2,18.2,19.0,mat='trim',off=0.1); s.box(-7,3,V0+4,V1-4,23.0,24.2,mat='trim')
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19.0m/total 23.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
