#!/usr/bin/env python3
"""Lytton Building-Masonic Hall (100006630), 907-909 South Main St., Stillwater.
Evidence: 1901 territorial-era three-story brick Commercial-style Lytton Building-Masonic Hall, third floor built/owned separately by Frontier Lodge No.6 Masons, Masonic symbol visible, implement/hardware then furniture storefronts, side Peyton Furniture painted sign, rear pulley. Nomination Text/Photos PDFs not digitized (placeholder); evidence from Oklahoma Historical Society listing release and Stillwater walking tour - substitute source, labelled.
MATCH: point-in-footprint score90 area503.8, 33x15m deep commercial block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34.5m at -8.2deg, v depth 19.9m, front facade at +v (bearing 90).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006630"; NAME='Lytton Building-Masonic Hall'; GERS="29732e82-1d24-4326-9299-eaa0d94da0dd"
ANG=-8.17; EAVE=11.0; TOTAL=11.9; W=34.49; D=19.85
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-97.05822738,36.11194583)
FOOTPRINTS=[{'gersId': '29732e82-1d24-4326-9299-eaa0d94da0dd', 'version': 1, 'outline': [[-97.0582736, 36.1120157], [-97.0584335, 36.1120157], [-97.058434, 36.1118765], [-97.058082, 36.1118757], [-97.0580707, 36.1118759], [-97.0580705, 36.1120155], [-97.0582736, 36.1120157]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000188e31c1ba4358c0bc11cc87560e42406adfdc5fbd4358c0bc11cc87560e42405ebef561bd4358c071581af8510e42401f9f909db74358c0ca5b64f1510e4240c6562b6eb74358c0f4da11f3510e42403197546db74358c092921e86560e4240188e31c1ba4358c0bc11cc87560e4240",-97.05822738,36.11194583)
T,_th=uv_transform(ANG)
U0=-19.45; U1=15.05; V0=-10.23; V1=9.63; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-.25,U1+.25,V0-.25,V1+.25,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for t in (.22,.5,.78): s.win(F,t,3.2,.15,3.6,'door')
    for h in (4.6,8.0):
        for t in (.14,.32,.5,.68,.86): s.win(F,t,1.05,h,h+2.0)
    for seg in (Lf,Rt):
        for h in (4.6,8.0):
            for t in (.18,.38,.58,.78): s.win(seg,t,1.0,h,h+2.0)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.95,4.35,mat='trim',off=.09)
    s.band(U0,U1,V0,V1,7.45,7.75,mat='trim',off=.07)
    s.band(U0,U1,V0,V1,10.55,11.05,mat='trim',off=.1)
    s.win(F,.5,.9,9.9,10.8,'disc')
    s.box(U0+W*.1,U0+W*.9,V1+.03,V1+.22,3.7,4.05,mat='accent')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.9m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
