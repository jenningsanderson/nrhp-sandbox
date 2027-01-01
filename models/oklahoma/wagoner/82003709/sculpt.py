#!/usr/bin/env python3
"""Cobb Building (82003709), 203 E. Cherokee St., Wagoner.
Evidence: Text+photos: 1895 flat-roofed two-story commercial 62x75ft cedar/pressed-tin/red brick running bond sandstone foundation, front two bays four windows each plus separator, pressed-tin parapet fluted cupolas at ends lantern-like centre, carved wood posts storefront, side/rear segmental-arch fixed windows. Photos viewed.
MATCH: identity_held merged: chosen 1355m2 merged block footprint dist15.3m over small fragments; modelled documented 62x75ft block at NRHP point within merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 18.9x22.9m at centre (6.46,-14.54), front S, eave 8.0m total 9.2m.
Gaps: footprint merged/too-big; cupolas as pinnacles; exact sub-block position approximate. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003709"; NAME='Cobb Building'; GERS="62a65527-636b-441c-a01e-9a012c20032a"
ANG=0; EAVE=8.0; TOTAL=9.2; W=18.9; D=22.9; CU=6.46; CV=-14.54
WALL=[0.45, 0.26, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.376501,35.960585)
FOOTPRINTS=[{'gersId': '62a65527-636b-441c-a01e-9a012c20032a', 'version': 2, 'outline': [[-95.3767348, 35.9603559], [-95.3765039, 35.9603501], [-95.3764976, 35.9605143], [-95.3764532, 35.9605132], [-95.3764474, 35.9606655], [-95.3763299, 35.9606626], [-95.3763245, 35.9608052], [-95.3767173, 35.9608151], [-95.3767348, 35.9603559]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f750476c1cd857c0a5822ff1ecfa41404154d0a318d857c0ec1a88c0ecfa414070c1638918d857c090ebf021f2fa41405f9e29cf17d857c02bb0b618f2fa414083ead5b617d857c09f724c16f7fa4140724001ca15d857c0c3bef8fdf6fa4140bf0b5bb315d857c0d3e92faafbfa414098d5e0221cd857c061003cfdfbfa4140f750476c1cd857c0a5822ff1ecfa4140",-95.376501,35.960585)
T,_th=uv_transform(ANG)
F=((15.91, -25.99), (-2.9899999999999993, -25.99)); Bk=((-2.9899999999999993, -3.09), (15.91, -3.09)); Lf=((15.91, -25.99), (15.91, -3.09)); Rt=((-2.9899999999999993, -3.09), (-2.9899999999999993, -25.99))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-2.99,15.91,-25.99,-3.09,0,8.0)
    s.box(-2.99,15.91,-25.99,-3.09,8.0,8.28,mat='roof')  # flat roof/parapet cap
    for t in (0.08, 0.29, 0.71, 0.92): s.win(F,t,2.0,0.35,3.1)  # storefronts
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Bk,t,1.5,0.95,3.35,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(Lf,t,1.5,0.95,3.35,'rect'); s.win(Rt,t,1.5,0.95,3.35,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(F,t,1.5,4.95,7.35,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Bk,t,1.5,4.95,7.35,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(Lf,t,1.5,4.95,7.35,'rect'); s.win(Rt,t,1.5,4.95,7.35,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-2.94,-2.04,-25.94,-25.04,8.00,9.00,mat='wall')  # parapet turret/pier
    s.cone(-2.49,-25.49,0.62,9.00,9.90,seg=8)
    s.box(14.96,15.86,-25.94,-25.04,8.00,9.00,mat='wall')  # parapet turret/pier
    s.cone(15.41,-25.49,0.62,9.00,9.90,seg=8)
    s.box(-2.94,-2.04,-4.04,-3.14,8.00,9.00,mat='wall')  # parapet turret/pier
    s.cone(-2.49,-3.59,0.62,9.00,9.90,seg=8)
    s.box(14.96,15.86,-4.04,-3.14,8.00,9.00,mat='wall')  # parapet turret/pier
    s.cone(15.41,-3.59,0.62,9.00,9.90,seg=8)
    s.box(-2.61,15.53,-26.21,-25.99,7.40,8.25,mat='trim')  # sign/frieze band, lettering not modelled
    s.band(-2.99,15.91,-25.99,-3.09,3.80,4.12,mat='trim',off=0.08)
    s.steps(((15.91, -25.99), (-2.9899999999999993, -25.99)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
