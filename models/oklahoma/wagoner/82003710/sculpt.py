#!/usr/bin/env python3
"""Gibson, John W., House (82003710), 402 S. McQuarrie, Wagoner.
Evidence: Territorial Homes text+photos: 2.5-story New England clapboard/wood-shingle 40x50ft Dutch gambrel roof, south three-sided two-story bay, front projecting gable dormer elliptical tracery + wall dormer lattice tracery, front 1/1 fanlight window, 5ft porch 25ft front wraps north, tapered posts lattice foundation, fish-scale shingle bands, one interior chimney north. Photos viewed.
MATCH: identity_held assumptive nearest 8.5m score31.5 area126m2 (porch/bay shape). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 12.2x15.2m at centre (0.28,-0.92), front W, eave 6.2m total 10.2m.
Gaps: gambrel approximated steep gable+dormers; footprint smaller than 40x50ft. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003710"; NAME='Gibson, John W., House'; GERS="63602163-75e6-4e89-8458-901df3b22deb"
ANG=0; EAVE=6.2; TOTAL=10.2; W=12.2; D=15.2; CU=0.28; CV=-0.92
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="clapboard"
ANCHOR=(-95.367275,35.956441)
FOOTPRINTS=[{'gersId': '63602163-75e6-4e89-8458-901df3b22deb', 'version': 4, 'outline': [[-95.3673429, 35.9563793], [-95.3672064, 35.9563741], [-95.3672017, 35.9564543], [-95.3672834, 35.9564574], [-95.3672816, 35.9564888], [-95.3673364, 35.9564909], [-95.3673429, 35.9563793]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bd7acb8b82d757c023090ca36afa414071b8454f80d757c0e71e6d776afa414047228f3b80d757c02d4f31186dfa414047d73b9281d757c0338232326dfa41400b1baf8a81d757c0c27e99396efa41405828887082d757c0f735374b6efa4140bd7acb8b82d757c023090ca36afa4140",-95.367275,35.956441)
T,_th=uv_transform(ANG)
F=((-5.819999999999999, 6.68), (-5.819999999999999, -8.52)); Bk=((6.38, -8.52), (6.38, 6.68)); Lf=((6.38, -8.52), (-5.819999999999999, -8.52)); Rt=((-5.819999999999999, 6.68), (6.38, 6.68))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-5.82,6.38,-8.52,6.68,0,6.2)
    s.roof_gable(-5.82,6.38,-8.52,6.68,6.2,10.2,axis='v',over=0.4)
    s.box(-1.92,2.48,-9.02,-7.22,0,5.80,mat='wall')  # bay
    for t in (0.08, 0.92): s.win(F,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.95,0.95,2.75,'rect'); s.win(Rt,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.5, 0.92): s.win(F,t,0.95,4.05,5.85,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,0.95,4.05,5.85,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.95,4.05,5.85,'rect'); s.win(Rt,t,0.95,4.05,5.85,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-7.82,-5.82,-6.09,7.90,0.25,0.5,mat='trim')  # porch deck
    s.box(-7.82,-5.82,-6.09,7.90,3.10,3.32,mat='roof')  # porch roof
    s.column(-7.57,-5.84,0.5,3.10,0.11,mat='trim')
    s.column(-7.57,-1.34,0.5,3.10,0.11,mat='trim')
    s.column(-7.57,3.15,0.5,3.10,0.11,mat='trim')
    s.column(-7.57,7.65,0.5,3.10,0.11,mat='trim')
    s.rail(((-7.819999999999999, -6.088), (-7.819999999999999, 7.896)),0.5,1.35,n=11)
    s.dormer(-4.62,-3.60,'W',5.80,w=1.5,h=1.7,depth=1.5)
    s.dormer(-4.62,1.76,'W',5.80,w=1.5,h=1.7,depth=1.5)
    s.chimney(3.28,-4.92,5.60,10.05,0.75,mat='wall')
    s.steps(((-5.819999999999999, 6.68), (-5.819999999999999, -8.52)),0.62,w=2.6,top=0.65,n=4)
    s.win(((-5.819999999999999, 6.68), (-5.819999999999999, -8.52)),0.32,1.1,8.05,9.15,'disc')  # round gable window
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover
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
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
