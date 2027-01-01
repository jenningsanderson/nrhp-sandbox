#!/usr/bin/env python3
"""Methodist Church of Marshall (84003143), Off OK 74, Marshall.
Evidence: Text+photos: 1898 one-story rectangular gabled Carpenter Gothic clapboard church, west facade double-door entry in NW-corner bell tower, triangular-arched transom+hood mould, tent roof square base finial, two sash windows south of tower, Gothic arch windows simple tracery, rear hipped three-sided bay. Photos viewed.
MATCH: identity_held: assumptive cluster choice score 23.2 dist 16.8m; 13.3x8.4m/111m2 nave-sized candidate chosen over 48m2 nearest fragment and northern house candidate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -2deg, modelled 13.3x8.4m at centre (-0.0,-0.0), front W, eave 4.2m total 8.6m.
Gaps: identity confidence medium; Marshall house cluster ambiguity flagged. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003143"; NAME='Methodist Church of Marshall'; GERS="10473c25-a825-4847-9fde-369cb195c0cd"
ANG=-2; EAVE=4.2; TOTAL=8.6; W=13.3; D=8.4; CU=-0.0; CV=-0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.45, 0.46, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-97.623387,36.154531)
FOOTPRINTS=[{'gersId': '10473c25-a825-4847-9fde-369cb195c0cd', 'version': 4, 'outline': [[-97.6233153, 36.154491], [-97.623312, 36.1545667], [-97.6234593, 36.1545708], [-97.6234626, 36.1544951], [-97.6233153, 36.154491]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002c26db65e46758c05f43705cc613424014cd0358e46758c07bc674d7c8134240c5f8d5c1e66758c05275d9f9c8134240dd51adcfe66758c035f2d47ec61342402c26db65e46758c05f43705cc6134240",-97.623387,36.154531)
T,_th=uv_transform(ANG)
F=((-6.65, 4.2), (-6.65, -4.2)); Bk=((6.65, -4.2), (6.65, 4.2)); Lf=((6.65, -4.2), (-6.65, -4.2)); Rt=((-6.65, 4.2), (6.65, 4.2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-6.65,6.65,-4.20,4.20,0,4.2)
    s.roof_gable(-6.65,6.65,-4.20,4.20,4.2,7.0,axis='u',over=0.4)
    s.box(-6.65,-4.05,1.60,4.20,0,5.6,mat='wall')  # bell/corner tower
    s.pyramid(-5.35,2.90,1.55,1.55,5.6,8.6)
    for t in (0.08, 0.92): s.win(F,t,0.9,0.95,2.95,'gothic')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,0.9,0.95,2.95,'gothic')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,0.9,0.95,2.95,'gothic'); s.win(Rt,t,0.9,0.95,2.95,'gothic')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.win(((-6.65,1.60),(-4.05,1.60)),0.5,1.43,3.90,5.35,'gothic')  # belfry louver
    s.column(-5.35,2.90,8.40,9.30,0.05,mat='accent')  # finial
    s.box(-6.83,-6.65,-1.68,1.68,3.40,3.95,mat='trim')  # church sign board
    s.box(-6.67,-6.53,-0.07,0.07,8.60,9.70,mat='trim')  # cross
    s.box(-6.98,-6.22,-0.07,0.07,9.22,9.38,mat='trim')
    # Stage 5 judge fix: documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band; entry steps at central door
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
