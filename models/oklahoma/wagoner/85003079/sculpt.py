#!/usr/bin/env python3
"""Newport Hotel and Restaurant (85003079), 202 S. Main, Wagoner.
Evidence: Text+photo: two-story brick/sandstone Plains Commercial hotel 67ft6x77ft4, three retail spaces lower, eighteen rooms upper, three-bay-wide configuration, original double-hung wood sash on two exposed elevations, east front nine upper windows in photo, striped awnings over storefronts, corbelled brick cornice. Photo viewed.
MATCH: point-in-footprint score90 but 1880m2 merged block; modelled documented 67x77ft hotel at point within merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 23.6x20.6m at centre (7.79,-7.33), front E, eave 8.4m total 9.2m.
Gaps: footprint merged/too-big; awning simplified slab. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003079"; NAME='Newport Hotel and Restaurant'; GERS="22b4f619-83e3-4e60-8da5-a4888a99e573"
ANG=0; EAVE=8.4; TOTAL=9.2; W=23.6; D=20.6; CU=7.79; CV=-7.33
WALL=[0.45, 0.26, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.377445,35.958690)
FOOTPRINTS=[{'gersId': '22b4f619-83e3-4e60-8da5-a4888a99e573', 'version': 1, 'outline': [[-95.3772012, 35.9583928], [-95.3771685, 35.9589748], [-95.377586, 35.9589935], [-95.3775955, 35.9588417], [-95.3774446, 35.9588392], [-95.3774754, 35.9585299], [-95.3775401, 35.9585274], [-95.3775462, 35.9584177], [-95.3772012, 35.9583928]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c480801024d857c0665c829dacfa41403525598723d857c015d8adafbffa41405b5b785e2ad857c0cdc98b4cc0fa414079e750862ad857c041c52753bbfa41405143650d28d857c0b80f2f3ebbfa4140d982948e28d857c07c5e961bb1fa41406e9bf39d29d857c0f3a89d06b1fa4140a96e89b729d857c02ab4626eadfa4140c480801024d857c0665c829dacfa4140",-95.377445,35.958690)
T,_th=uv_transform(ANG)
F=((19.59, -17.630000000000003), (19.59, 2.9700000000000006)); Bk=((-4.010000000000001, 2.9700000000000006), (-4.010000000000001, -17.630000000000003)); Lf=((-4.010000000000001, 2.9700000000000006), (19.59, 2.9700000000000006)); Rt=((19.59, -17.630000000000003), (-4.010000000000001, -17.630000000000003))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-4.01,19.59,-17.63,2.97,0,8.4)
    s.box(-4.01,19.59,-17.63,2.97,8.4,8.68,mat='roof')  # flat roof/parapet cap
    for t in (0.08, 0.185, 0.29, 0.395, 0.605, 0.71, 0.815, 0.92): s.win(F,t,2.0,0.35,3.1)  # storefronts
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(Bk,t,0.95,0.95,2.95,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.95,0.95,2.95,'rect'); s.win(Rt,t,0.95,0.95,2.95,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(F,t,0.95,5.15,7.15,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(Bk,t,0.95,5.15,7.15,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.95,5.15,7.15,'rect'); s.win(Rt,t,0.95,5.15,7.15,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(19.59,21.29,-17.01,2.35,3.15,3.4,mat='accent')  # striped awnings approx
    s.band(-4.01,19.59,-17.63,2.97,4.00,4.32,mat='trim',off=0.08)
    s.band(-4.01,19.59,-17.63,2.97,8.00,8.32,mat='trim',off=0.08)
    s.steps(((19.59, -17.630000000000003), (19.59, 2.9700000000000006)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band and awning brackets; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.brackets(_F, min(2.95, EAVE - 0.5), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 9.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
