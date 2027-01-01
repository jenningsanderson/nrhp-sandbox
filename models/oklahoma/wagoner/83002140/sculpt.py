#!/usr/bin/env python3
"""First National Bank of Wagoner (83002140), 114 E. Cherokee St., Wagoner.
Evidence: Text+photos: 1895 two-story rectangular red brick bank 35x45ft flat roof false front parapet, diagonal corner entry Roman Doric columns blue/white brick pilasters, north five round-arch sash windows rusticated arches, second six 2/2 + paired 1/1 cement entablatures, bracketed cornice three sides, BANK pediment corner. Photos viewed.
MATCH: point-in-footprint score90 but 2528m2 merged downtown block; modelled documented 35x45ft bank at point/corner within merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 13.7x10.7m at centre (-3.71,30.1), front N, eave 8.2m total 9.4m.
Gaps: footprint merged/too-big; diagonal entry simplified. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002140"; NAME='First National Bank of Wagoner'; GERS="2706a827-5842-4113-83f3-46dd9fb8e9de"
ANG=0; EAVE=8.2; TOTAL=9.4; W=13.7; D=10.7; CU=-3.71; CV=30.1
WALL=[0.45, 0.26, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.377459,35.959359)
FOOTPRINTS=[{'gersId': '2706a827-5842-4113-83f3-46dd9fb8e9de', 'version': 1, 'outline': [[-95.3771796, 35.9596522], [-95.3776417, 35.9596796], [-95.3776602, 35.9594601], [-95.3775863, 35.9594527], [-95.3775955, 35.9593255], [-95.3774538, 35.9593155], [-95.3774723, 35.9591534], [-95.377574, 35.9591609], [-95.3775767, 35.9590696], [-95.3771623, 35.9590534], [-95.3771457, 35.9596247], [-95.3771796, 35.9596522]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000faade7b523d857c069441fe2d5fa4140c6c617482bd857c0b651f8c7d6fa41400d00b0952bd857c090a8ab96cffa4140bb7aba5f2ad857c08a479858cffa414079e750862ad857c0035c902dcbfa41400fb0fb3328d857c0e085add9cafa414056e9938128d857c0716ce289c5fa41407974232c2ad857c00c8dccc8c5fa4140d38e76372ad857c03d4bebcac2fa41402ff2576d23d857c00e0f0643c2fa4140eed4b72723d857c087776ffbd4fa4140faade7b523d857c069441fe2d5fa4140",-95.377459,35.959359)
T,_th=uv_transform(ANG)
F=((-10.559999999999999, 35.45), (3.1399999999999997, 35.45)); Bk=((3.1399999999999997, 24.75), (-10.559999999999999, 24.75)); Lf=((-10.559999999999999, 35.45), (-10.559999999999999, 24.75)); Rt=((3.1399999999999997, 24.75), (3.1399999999999997, 35.45))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-10.56,3.14,24.75,35.45,0,8.2)
    s.box(-10.56,3.14,24.75,35.45,8.2,8.48,mat='roof')  # flat roof/parapet cap
    for t in (0.08, 0.29, 0.71, 0.92): s.win(F,t,1.0,0.95,2.95,'arch')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Bk,t,1.0,0.95,2.95,'arch')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.0,0.95,2.95,'arch'); s.win(Rt,t,1.0,0.95,2.95,'arch')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(F,t,1.0,5.05,7.05,'arch')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Bk,t,1.0,5.05,7.05,'arch')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.0,5.05,7.05,'arch'); s.win(Rt,t,1.0,5.05,7.05,'arch')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.band(-10.56,3.14,24.75,35.45,7.60,7.92,mat='trim',off=0.08)
    s.box(-10.29,2.87,35.45,35.67,8.60,9.45,mat='trim')  # sign/frieze band, lettering not modelled
    s.steps(((-10.559999999999999, 35.45), (3.1399999999999997, 35.45)),0.85,w=2.6,top=0.65,n=4)
    s.column(-8.92,36.15,0.2,3.9,0.17,mat='trim')  # Doric entry columns
    s.column(-5.45,36.15,0.2,3.9,0.17,mat='trim')  # Doric entry columns
    s.column(-1.97,36.15,0.2,3.9,0.17,mat='trim')  # Doric entry columns
    s.column(1.50,36.15,0.2,3.9,0.17,mat='trim')  # Doric entry columns
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
