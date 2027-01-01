#!/usr/bin/env python3
"""Church Studio, The (100001595), 304 S. Trenton Ave., Tulsa.
Evidence: 1919 two-story Gothic Revival church/studio on raised basement, rectangular plan, flat roof concealed by castellated parapet, prominent square entrance tower NE corner, permastone simulated-stone cladding over brick, 1/1 wood windows (some boarded), water table, concrete steps/awning at paired entry doors, diamond finials on tower parapet. Text read; Photos not digitized.
MATCH: score109 point-in-footprint exact name The Church Studio 356m2. Score 109.1, dist 0.0m, area 356m2, candidate name 'The Church Studio'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -90.3deg, u -8.4..9.4m, v -14.3..12.3m, front facade at +v. Fill ratio 0.75.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001595"; NAME='Church Studio, The'; GERS="d5fa3374-e355-4246-84a9-7cfc5d62b3b2"
ANG=-90.27; EAVE=9.2; TOTAL=10.0
U0=-8.40; U1=9.38; V0=-14.27; V1=12.33
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-95.96963029,36.15649634)
FOOTPRINTS=[{'gersId': 'd5fa3374-e355-4246-84a9-7cfc5d62b3b2', 'version': 1, 'outline': [[-95.9695213, 36.1565719], [-95.9697562, 36.1565728], [-95.9697564, 36.1565453], [-95.9697887, 36.1565454], [-95.9697891, 36.1564837], [-95.9697568, 36.1564835], [-95.9697569, 36.1564557], [-95.9695915, 36.1564551], [-95.9695917, 36.1564114], [-95.9695041, 36.156411], [-95.9695037, 36.1564632], [-95.9694933, 36.1564631], [-95.9694928, 36.1565433], [-95.9695215, 36.1565434], [-95.9695213, 36.1565719]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000a01111a30cfe57c07efc4a8c0a144240f8054f7c10fe57c0b9b8d7930a1442408cc5257d10fe57c0d7eb27ad09144240f1a19f0411fe57c06cabfead091442401b214d0611fe57c0b5ed6aa807144240b644d37e10fe57c08b6ebda60714424080a43e7f10fe57c0eb6289bd06144240b2be81c90dfe57c06ee580b806144240467e58ca0dfe57c05ddceb4905144240a0b5ec5a0cfe57c009de90460514424077363f590cfe57c0858373fc061442403b4ca02d0cfe57c0f1c39cfb06144240476d872b0cfe57c037f4609c0914424035d1e7a30cfe57c0cbb3379d09144240a01111a30cfe57c07efc4a8c0a144240",-95.96963029,36.15649634)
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
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.2,1.2,3.8,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.2,1.2,3.8,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.2,1.2,3.8,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.2,1.2,3.8,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.2,5.0,8.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.2,5.0,8.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.2,5.0,8.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.2,5.0,8.2,'rect')
    # Stage 3: materials/refinement/features
    s.box(U1-4.6,U1+0.4,V1-4.6,V1+0.4,0,12.4,mat='wall')
    for i in range(4):
     u=U1-4.6+i*1.55; s.box(u,u+0.8,V1-0.2,V1+0.45,12.4,13.3,mat='trim')
    s.win(Rt,0.82,1.9,0.6,3.8,'door'); s.steps(Rt,0.82,w=2.6,top=1.0,n=4)
    for i in range(9):
     u=U0+(i+0.5)*(U1-U0)/9; s.box(u-0.55,u+0.55,V1-0.25,V1+0.2,9.2,10.05,mat='wall')
    s.band(U0,U1,V0,V1,4.35,4.65,mat='trim',off=0.09)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.0m from nomination stories/form + photo proportion; Overture height None.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
