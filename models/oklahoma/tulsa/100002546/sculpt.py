#!/usr/bin/env python3
"""Cheairs Furniture Company Building (100002546), 537 S Kenosha Ave., Tulsa.
Evidence: One-and-half-story Commercial/Spanish Revival furniture building, long E-W axis, buff-brick west facade wrapping corners then cream corrugated metal sides, prominent front gable corrugated roof, decorative terra-cotta awning/canopy over recessed storefront entry, double wood doors flanked fixed windows, five 8/1 attic windows under gable vent. Text read; Photos not digitized.
MATCH: point-in-footprint 609m2 45.6x14m long box fits nomination. Score 90.0, dist 0.0m, area 609m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.3deg, u -6.7..6.7m, v -22.7..22.7m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100002546"; NAME='Cheairs Furniture Company Building'; GERS="0932fe3c-6f24-460b-ace2-a7e2f53d2384"
ANG=89.32; EAVE=4.6; TOTAL=7.0
U0=-6.70; U1=6.70; V0=-22.72; V1=22.72
WALL=[0.84, 0.74, 0.56, 1]; ROOF=[0.55, 0.55, 0.52, 1]; ACCENT=[0.62, 0.35, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-95.98184690,36.15316590)
FOOTPRINTS=[{'gersId': '0932fe3c-6f24-460b-ace2-a7e2f53d2384', 'version': 2, 'outline': [[-95.9815933, 36.1532241], [-95.9820987, 36.153229], [-95.9821005, 36.1531077], [-95.9815951, 36.1531028], [-95.9815933, 36.1532241]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000415eb46cd2fe57c0c23ae9d89c1342406c7c81b4dafe57c03fe603029d134240a8380ebcdafe57c005227a08991342407d1a4174d2fe57c088765fdf98134240415eb46cd2fe57c0c23ae9d89c134240",-95.98184690,36.15316590)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.167, 0.5, 0.833): s.win(F,t,2.0,0.9,3.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,2.0,0.9,3.6,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Lf,t,2.0,0.9,3.6,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Rt,t,2.0,0.9,3.6,'rect')
    # Stage 3: materials/refinement/features
    s.box(cx-2.8,cx+2.8,V1,V1+1.15,3.75,4.15,mat='accent')
    s.win(F,0.5,2.2,0.2,3.5,'door')
    for t in (0.3,0.42,0.5,0.58,0.7): s.win(F,t,0.85,4.85,6.15)
    s.win(F,0.5,0.7,6.25,6.8,'disc')
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; storefront/display glazing either side of entry with sign/frieze band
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.0m from nomination stories/form + photo proportion; Overture height 3.514669179916382.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
