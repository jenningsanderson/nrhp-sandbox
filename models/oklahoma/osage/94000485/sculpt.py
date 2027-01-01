#!/usr/bin/env python3
"""Pawhuska Armory (94000485), 823 E. 8th St., Pawhuska.
Evidence read/viewed: Section 7 + photo: Pawhuska Armory WPA 1935-37 broad T, barrel-roof drill hall north parallel E 8th + narrower flat-roof admin south centered facing E 8th, rusticated coursed buff sandstone concrete coping, broad pediment pilasters above roofline at corners, elongated steel transom/hopper windows, complex south portal pediment parapet + Thunderbird plaque, groups of four windows flanking, overhead drill-hall door east.
MATCH: score 31.3 dist 8.7m area 1189.9m2 extents 38.1x42.2m T-plan, next candidate 39.4m; assumptive nearest identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 38.1m at -179.0deg, v depth 42.2m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="94000485"; NAME='Pawhuska Armory'; GERS="a7fbda9f-6218-418c-ae8f-bb99e6281b95"
ANG=-179.0; EAVE=6.2; TOTAL=9.2; W=38.1; D=42.2
WALL=[0.72, 0.63, 0.5, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.32841499,36.66577761)
FOOTPRINTS=[
 {'gersId': 'a7fbda9f-6218-418c-ae8f-bb99e6281b95', 'version': 4, 'outline': [[-96.3281651, 36.6658177], [-96.3281706, 36.6660564], [-96.3285969, 36.6660501], [-96.3285915, 36.6658135], [-96.3285176, 36.6658146], [-96.3285156, 36.6657307], [-96.3284781, 36.6657313], [-96.3284776, 36.6657076], [-96.3285139, 36.6657071], [-96.328513, 36.6656692], [-96.3284353, 36.6656703], [-96.3284359, 36.6656975], [-96.3283769, 36.6656983], [-96.3283772, 36.6657112], [-96.3283611, 36.6657115], [-96.3283635, 36.6658147], [-96.3281651, 36.6658177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000120c31a8001558c0894caf83395542408fa042bf001558c050a50b564155424049c44abb071558c0af7f322141554240978fa4a4071558c01ede736039554240440aaf6e061558c08319ae6939554240748e4b66061558c0ba38e0a936554240f13c02c9051558c037b6e8ae36554240fd5de9c6051558c06d5919e83555424003322a5f061558c0859be7e335554240e5d3635b061558c02dfaf9a53455424086167e15051558c0923534af3455424045550218051558c0b5c35f9335554240c2908b20041558c05cc0159a3555424022b0cd21041558c05b4a4c0636554240d47146de031558c01a89d00836554240ce6c57e8031558c018d9846a39554240120c31a8001558c0894caf8339554240",-96.32841499,36.66577761)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE,mat='roof')  # flat admin roof/coping
    s.roof_gable(-W2,W2,2,D2,EAVE,TOTAL,axis='u',over=0.3)  # barrel drill hall north (gable approx)
    s.walls(-11,11,-D2,2,0,EAVE)  # T admin stem emphasis
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.143, 0.286, 0.429, 0.571, 0.714, 0.857): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.143, 0.286, 0.429, 0.571, 0.714, 0.857): s.win(Bk,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-2.2,2.2,-D2-0.8,-D2,0,8.2,mat='wall')  # south portal
    s.box(-1.4,1.4,-D2-0.95,-D2-0.8,5.8,7.0,mat='accent')  # Thunderbird plaque band
    for u in (-W2+1.2,-6,6,W2-1.2): s.box(u-0.7,u+0.7,-D2-0.35,-D2,0,7.6,mat='wall')  # pediment pilasters
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; entry transom light and continuous sill band; entry steps at central door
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.2m from nomination stories/dimensions + photo proportion; Overture height 6.217559337615967 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
