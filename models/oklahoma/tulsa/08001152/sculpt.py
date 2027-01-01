#!/usr/bin/env python3
"""Mayo Building (08001152), 420 S. Main St., Tulsa.
Evidence: 1910/1914/1917 Classical Revival office building 100x140ft, nine office floors over ground level, light brick east/south facades, granite ground floor, recessed main entry with flat aluminum marquee 'MAYO', storefronts both sides, flat tar/gravel roof with elevator penthouse. Text read.
MATCH: REJECTED point-adjacent Palace/Tulsa World/Reunion polygons; chose exact-name Mayo Building 1195m2 (100x140ft=1301m2) 101m S, height31.8m. identity_held point-displaced. Score 25.0, dist 101.3m, area 1195m2, candidate name 'Mayo Building'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -67.6deg, u -15.4..15.3m, v -17.8..25.2m, front facade at +v. Fill ratio 0.90.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08001152"; NAME='Mayo Building'; GERS="ff93662b-22bd-4baf-9a40-b622e62b8dd0"
ANG=-67.58; EAVE=32.0; TOTAL=34.0
U0=-15.41; U1=15.30; V0=-17.82; V1=25.20
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-95.99056570,36.15157171)
FOOTPRINTS=[{'gersId': 'ff93662b-22bd-4baf-9a40-b622e62b8dd0', 'version': 3, 'outline': [[-95.9906819, 36.151383], [-95.9902416, 36.1515307], [-95.9903735, 36.151787], [-95.9908144, 36.1516391], [-95.9907572, 36.151528], [-95.9904687, 36.1516248], [-95.9904502, 36.1515889], [-95.9907381, 36.1514922], [-95.9906819, 36.151383]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004e4f0e5567ff57c0cf15a58460134240e1c84d1e60ff57c0856ba45b65134240ce54884762ff57c09e7aa4c16d134240fa19cd8069ff57c0bea5f7e868134240b311e39068ff57c0d236fe44651342408b8dd4d663ff57c09ba102716813424044543c8963ff57c0e3f7db4367134240ad99c64068ff57c0af4cae18641342404e4f0e5567ff57c0cf15a58460134240",-95.99056570,36.15157171)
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
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,4.6,7.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,4.6,7.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,4.6,7.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,4.6,7.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,7.8,10.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,7.8,10.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,7.8,10.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,7.8,10.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,11.0,13.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,11.0,13.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,11.0,13.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,11.0,13.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,14.2,16.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,14.2,16.8,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,14.2,16.8,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,14.2,16.8,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,17.4,20.0,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,17.4,20.0,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,17.4,20.0,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,17.4,20.0,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,20.6,23.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,20.6,23.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,20.6,23.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,20.6,23.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,23.8,26.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,23.8,26.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,23.8,26.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,23.8,26.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.4,27.0,29.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.4,27.0,29.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,27.0,29.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,27.0,29.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.3,30.0,31.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.3,30.0,31.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.3,30.0,31.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.3,30.0,31.6,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0,U1,V0,V1,0,4.4,mat='accent')
    for t in (0.18,0.5,0.82): s.win(F,t,3.2,0.2,3.9,'door')
    s.box(cx-3.6,cx+3.6,V1,V1+1.8,3.9,4.25,mat='trim')
    s.box(cx-5,cx+5,cy-4,cy+4,32.0,34.6,mat='wall')
    s.band(U0,U1,V0,V1,31.4,32.0,mat='trim',off=0.12)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; documented canopy/awning slab on brackets over entry with sign/frieze band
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 32.0m/total 34.0m from nomination stories/form + photo proportion; Overture height 31.789400100708008.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
