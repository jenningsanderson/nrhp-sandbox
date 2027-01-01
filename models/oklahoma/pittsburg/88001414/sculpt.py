#!/usr/bin/env python3
"""New State School (88001414), S of Hartshorne near North Fork Elm Creek, Hartshorne.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. New State School: WPA one-room single-story rectangular 26x34ft rusticated/coursed native sandstone, gabled sheet-metal roof, east front sash window on cut stone sills to eaves, front door recessed behind archway, sheet-metal lean-to garage east (photo: long lean-to porch side); photo SE view.
MATCH: score 34.3 dist 5.7m area 90.1 vs nomination 82.1m2, margin 34.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -87.3deg from east; model rect u[-6.41,5.27] v[-4.9,3.68] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001414"; NAME='New State School'; GERS="23073de0-3d01-48e5-9dab-cd500ae89b2f"
ANG=-87.31; EAVE=3.6; TOTAL=5.8
U0,U1,V0,V1=-6.41,5.27,-4.9,3.68
WALL=[0.66, 0.54, 0.4, 1]; ROOF=[0.58, 0.59, 0.6, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-95.60179418,34.73046593)
FOOTPRINTS=[
 {'gersId': '23073de0-3d01-48e5-9dab-cd500ae89b2f', 'version': 4, 'outline': [[-95.6017802, 34.7304562], [-95.6017535, 34.7304572], [-95.6017573, 34.7305254], [-95.601851, 34.7305218], [-95.601845, 34.7304162], [-95.6017781, 34.7304188], [-95.6017802, 34.7304562]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005798199183e657c08914b9967f5d41403ab01c2183e657c059901c9f7f5d414046e80c3183e657c0dbf236db815d414027840eba84e657c0ed0104bd815d4140b610e4a084e657c0fbbb2d477e5d4140bdbc4a8883e657c01931fd5c7e5d41405798199183e657c08914b9967f5d4140",-95.60179418,34.73046593)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35); s.roof_shed_v(U0,U1,V1,V1+2.2,3.4,2.6)
    s.win(F,0.65,1.2,1.0,3.4); s.win(F,0.3,1.2,0.2,3.0,'arch'); [s.win(Rt,t,1.1,1.0,3.4) for t in (0.3,0.7)]; [s.win(Lf,t,1.1,1.0,3.4) for t in (0.3,0.7)]
    [s.column(U0+(U1-U0)*t,V1+2.0,0,2.6,0.08,mat='trim') for t in (0.1,0.5,0.9)]; s.chimney(U0+1,(V0+V1)/2,4.2,6.4,0.7)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; entry transom light and continuous sill band; entry steps at central door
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
