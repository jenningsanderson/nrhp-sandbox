#!/usr/bin/env python3
"""Cole Chapel School (88001411), N of Hartshorne, Hartshorne.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. Cole Chapel School: WPA one-room, single-story rectangular 55x24ft cut/roughly coursed native sandstone, gabled roof, west front wood sash windows on cut stone sills reaching to eaves, arched front doorway covered by small porch; photo NE view.
MATCH: score 34.4 dist 5.6m area 94.1 vs nomination 122.6m2, margin 34.4; identity_held (size smaller). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.4deg from east; model rect u[-5.65,5.65] v[-4.16,4.16] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001411"; NAME='Cole Chapel School'; GERS="223e0321-6fe6-424f-8bfa-1b1f74e7270b"
ANG=-89.35; EAVE=3.8; TOTAL=6.0
U0,U1,V0,V1=-5.65,5.65,-4.16,4.16
WALL=[0.66, 0.54, 0.4, 1]; ROOF=[0.58, 0.59, 0.6, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-95.54245560,34.90563323)
FOOTPRINTS=[
 {'gersId': '223e0321-6fe6-424f-8bfa-1b1f74e7270b', 'version': 4, 'outline': [[-95.5425019, 34.9056839], [-95.5425005, 34.9055817], [-95.5424093, 34.9055825], [-95.5424107, 34.9056848], [-95.5425019, 34.9056839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000025a1e359b8e257c0c2813573ed73414013640454b8e257c094ade419ea734140f6227fd5b6e257c03baa9a20ea73414008605edbb6e257c0fe3dc27aed73414025a1e359b8e257c0c2813573ed734140",-95.54245560,34.90563323)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    [s.win(F,t,1.1,1.0,3.5) for t in (0.25,0.75)]; s.win(F,0.5,1.2,0.2,3.0,'arch'); [s.win(Rt,t,1.1,1.0,3.5) for t in (0.3,0.7)]; [s.win(Lf,t,1.1,1.0,3.5) for t in (0.3,0.7)]
    s.box((U0+U1)/2-1.2,(U0+U1)/2+1.2,V1,V1+1.4,3.2,3.5,mat='roof'); [s.column((U0+U1)/2+dx,V1+1.2,0,3.2,0.08,mat='trim') for dx in (-1.0,1.0)]; s.chimney(U0+1,(V0+V1)/2,4.5,6.6,0.7); s.steps(F,0.5,w=1.8,top=0.5,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face; entry transom light and continuous sill band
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
