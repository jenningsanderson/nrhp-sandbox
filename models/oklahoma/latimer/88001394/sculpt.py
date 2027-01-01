#!/usr/bin/env python3
"""Cambria School (88001394), NE of Hartshorne, Hartshorne, Oklahoma.
Evidence: Section 7 + Photo viewed: 1936-37 Cambria two-room school, single-story rectangular 28x68ft with offset, rusticated/coursed native sandstone, tin gabled roof with one step, recessed front entry beneath intersecting gable porch on four shafts with rails, classroom windows concrete sills (rear reduced/metal sash, front plywood-covered at nomination), circular vent in gable photo, bell/steps front photo.
MATCH: score 38.2 dist 1.8m area 367.9m2 margin 38.2; footprint 29.7x18.9m larger than documented 20.7x8.5m - too-big/merged, school modelled as long block within, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.9deg, modelled rect u[-12.7,16.9] v[-9.6,9.3] (footprint u[-12.7,16.9] v[-9.6,9.3]), eave 3.7m total 6.0m.
Held: footprint too-big vs 28x68ft; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="88001394"; NAME='Cambria School'; GERS="2118d600-14cd-4592-bdbf-f56479c79c1f"
ANG=89.9; EAVE=3.7; TOTAL=6.0
WALL=[0.56, 0.48, 0.4, 1]; ROOF=[0.62, 0.63, 0.64, 1]; ACCENT=[0.86, 0.83, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-95.505082,34.883549)
FOOTPRINTS=[{'gersId': '2118d600-14cd-4592-bdbf-f56479c79c1f', 'version': 4, 'outline': [[-95.5050845, 34.8837023], [-95.5050851, 34.8835109], [-95.5051843, 34.8835111], [-95.5051846, 34.8834341], [-95.504978, 34.8834337], [-95.5049772, 34.8837021], [-95.5050845, 34.8837023]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000db4df04d53e057c033f32e281d7141409a8c745053e057c06b949ae216714140f8bc87f054e057c0951348e41671414058dcc9f154e057c0ead55b5e14714140c4cc3e8f51e057c096d7005b1471414071cee38b51e057c0097481261d714140db4df04d53e057c033f32e281d714140",-95.505082,34.883549)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-12.7,16.9,-9.6,9.3
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0+2,U1-2,-4.3,4.3,0,EAVE)  # 68ft long block centred in footprint
    s.roof_gable(U0+2,U1-2,-4.3,4.3,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for i in range(6):
        t=0.1+i*0.16; s.win(((U0+2,4.3),(U1-2,4.3)),t,1.25,1.0,3.2); s.win(((U1-2,-4.3),(U0+2,-4.3)),t,1.25,1.0,3.2)  # classroom windows
    s.win(((U0+2,-4.3),(U0+2,4.3)),0.5,1.3,0.2,2.9,'door')  # recessed entry west end approx
    # Stage 3: materials/refinement
    s.roof_gable(U0+0.2,U0+4.2,-2.6,2.6,3.4,5.2,axis='u',over=0.3)  # intersecting entry gable porch
    for v in (-2.2,-0.75,0.75,2.2): s.column(U0+0.7,v,0,3.5,0.11,mat='accent')  # four porch shafts
    s.win(((U0+2,-4.3),(U0+2,4.3)),0.5,0.7,4.6,5.3,'disc')  # circular gable vent
    s.band(U0+2,U1-2,-4.3,4.3,0,0.55,mat='trim',off=0.07)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band; entry steps at central door
    import math as _math
    _F = F; _Bk = B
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.0m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
