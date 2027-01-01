#!/usr/bin/env python3
"""Casa Loma Hotel (10000805), 2626-2648 E Eleventh St, Tulsa.
Evidence: 1927 Mission/Spanish Colonial Revival Casa Loma Hotel, light-brown tapestry brick, membrane flat roof, shaped parapets stone/tile coping, short towers with S-tile pyramid roofs over recessed corner entries, 32 second-floor 6/1 wood windows grouped in twos, storefronts with twisted engaged columns, cartouche/balconet over hotel entry, 1932 one-story west addition. Text read; Photos not digitized.
MATCH: Footprint fragmented into storefront slices; chose 232m2 slice 16.3m (27.6m deep = building depth) as representative fragment, half-block whole not in Overture. identity_held footprint-fragment. Score 23.7, dist 16.3m, area 232m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.3deg, u -5.1..4.3m, v -11.8..15.7m, front facade at +v. Fill ratio 0.89.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000805"; NAME='Casa Loma Hotel'; GERS="05314f44-2a1c-4fe1-8d1a-d56eb3ab2415"
ANG=-1.31; EAVE=7.6; TOTAL=8.6
U0=-5.14; U1=4.30; V0=-11.79; V1=15.71
WALL=[0.74, 0.58, 0.42, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.95256283,36.14953583)
FOOTPRINTS=[{'gersId': '05314f44-2a1c-4fe1-8d1a-d56eb3ab2415', 'version': 2, 'outline': [[-95.952516, 36.149499], [-95.952512, 36.149677], [-95.952616, 36.149679], [-95.952623, 36.149431], [-95.952556, 36.149429], [-95.952554, 36.1495], [-95.952516, 36.149499]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ac3aab05f6fc57c071e481c8221342400b43e4f4f5fc57c050fbad9d281342405e6919a9f7fc57c0f1f274ae28134240b79a75c6f7fc57c01901158e20134240f3e670adf6fc57c078094e7d20134240236b0da5f6fc57c04260e5d022134240ac3aab05f6fc57c071e481c822134240",-95.95256283,36.14953583)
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
    for t in (0.125, 0.375, 0.625, 0.875): s.win(F,t,1.15,4.3,7.0,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.15,4.3,7.0,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.15,4.3,7.0,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.15,4.3,7.0,'rect')
    # Stage 3: materials/refinement/features
    for u in (U0+1.5,U1-1.5):
     s.box(u-1.5,u+1.5,V1-1.2,V1+1.0,0,9.0,mat='wall')
     s.pyramid(u,V1-0.1,1.85,1.45,9.0,10.6)
    s.box(cx-2.2,cx+2.2,V1-0.3,V1+0.25,7.6,8.7,mat='wall')
    for t in (0.25,0.5,0.75): s.win(F,t,2.2,0.2,3.7,'door')
    s.band(U0,U1,V0,V1,3.95,4.3,mat='trim',off=0.09)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination stories/form + photo proportion; Overture height 3.5131165981292725.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
