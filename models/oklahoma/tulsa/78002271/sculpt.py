#!/usr/bin/env python3
"""Harwelden (78002271), 2210 S. Main St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Harwelden 1923, four-story English/French eclectic mansion, dark brick with light stone trim, steep slate gables, prominent polygonal bay tower with tall grouped windows + balustrade + pyramidal/gable cap at front corner, arched entrance, mullioned casements; photos front ESE + back from W.
MATCH: score 107.3 point-in-footprint area 414 name Harwelden Mansion exact. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.9deg from east; model rect u[-15.1,14.17] v[-7.39,9.79] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002271"; NAME='Harwelden'; GERS="29068549-6b9c-440f-aff6-0ba2cc7b2922"
ANG=89.93; EAVE=11; TOTAL=15
U0,U1,V0,V1=-15.1,14.17,-7.39,9.79
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.98791636,36.13200845)
FOOTPRINTS=[
 {'gersId': '29068549-6b9c-440f-aff6-0ba2cc7b2922', 'version': 2, 'outline': [[-95.9878679, 36.1320228], [-95.9878678, 36.1321366], [-95.987976, 36.1321367], [-95.987976, 36.1320922], [-95.9879959, 36.1320922], [-95.9879959, 36.1320626], [-95.9880252, 36.1320626], [-95.9880255, 36.131872], [-95.9878454, 36.1318718], [-95.9878454, 36.1319137], [-95.9878698, 36.1319137], [-95.9878697, 36.1319593], [-95.9878343, 36.1319593], [-95.9878343, 36.1320228], [-95.9878679, 36.1320228]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000002ad1483a39ff57c0c629841fe61042406071dd3939ff57c065cd23dae9104240e84eb0ff3aff57c0f98cfadae9104240e84eb0ff3aff57c04287af65e810424041c527533bff57c04287af65e810424041c527533bff57c02a03626de7104240ed670cce3bff57c02a03626de71042404d874ecf3bff57c00aa1832ee110424042a0e9db38ff57c0e021d62ce110424042a0e9db38ff57c07ab2518ce210424030ed404239ff57c07ab2518ce2104240668dd54139ff57c097f3d60ae41042407e175bad38ff57c097f3d60ae41042407e175bad38ff57c0c629841fe61042402ad1483a39ff57c0c629841fe6104240",-95.98791636,36.13200845)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-4,V0+2,V1-2,0,EAVE); s.roof_gable(U0+2,U1-4,V0+2,V1-2,EAVE,TOTAL,axis='u',over=0.35); s.prism([(U1-6,V1-8),(U1,V1-6),(U1,V1),(U1-6,V1)],0,11,mat='wall',cap='roof')
    [s.win(F,t,1.2,h,h+2.1) for t in (0.15,0.32,0.5,0.68) for h in (1.2,4.8,8.2)]; [s.win(Rt,t,1.4,h,h+2.4) for t in (0.82,0.92) for h in (4.8,8.2)]; s.win(Rt,0.87,1.6,0.2,3.4,'arch'); [s.win(Bk,t,1.2,h,h+2.1) for t in (0.25,0.5,0.75) for h in (1.2,4.8,8.2)]
    s.pyramid(U1-3,V1-4,3.4,4.2,11,15.5); s.band(U1-6,U1,V1-8,V1,10.6,11.1,mat='trim',off=0.09); [s.dormer(u,V1-3,'N',10.8,w=1.2,h=1.5) for u in (U0+7,(U0+U1)/2)]; s.chimney(U0+5,(V0+V1)/2,11,14.5,1.0)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11m/total 15m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
