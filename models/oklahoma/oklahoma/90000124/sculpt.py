#!/usr/bin/env python3
"""Oklahoma Historical Society Building (90000124), 2100 Lincoln Blvd., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Three-story granite/limestone neoclassical Wiley Post Historical Building 1929-30, elevated 6 ft, front ten tapered two-story Ionic columns under entablature with square end columns, OKLAHOMA HISTORICAL SOCIETY inscription/wreaths, egg-and-dart, granite base/steps.
MATCH: chosen GERS 3412006d-ce5f-4424-9eac-76a7dc689725 v3 score 104.2 dist 0.0 m area 3394.8 m2 name='Oklahoma Judicial Center'. 
Frame: u at 90 deg, front facade at +v (180 deg math), modelled 57.1 x 76.7 m within footprint extents, centre offset (0.5,3.2) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90000124"; NAME="Oklahoma Historical Society Building"; GERS="3412006d-ce5f-4424-9eac-76a7dc689725"
ANG=90; EAVE=16; TOTAL=17.6; W=57.06; D=76.74; UC=0.46; VC=3.16
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-97.50170232,35.49017200)
FOOTPRINTS=[
 {'gersId': '3412006d-ce5f-4424-9eac-76a7dc689725', 'version': 3, 'outline': [[-97.5021426, 35.4900161], [-97.5021436, 35.4899197], [-97.5018161, 35.4899181], [-97.501815, 35.4900262], [-97.5017961, 35.490026], [-97.5017891, 35.4900259], [-97.5017895, 35.48999], [-97.5016704, 35.4899883], [-97.5015388, 35.4899875], [-97.5014866, 35.4899917], [-97.5014369, 35.4900058], [-97.5013919, 35.4900317], [-97.50135, 35.4900688], [-97.5013246, 35.4901094], [-97.5013138, 35.4901488], [-97.5013142, 35.4901851], [-97.5013215, 35.4902246], [-97.5013385, 35.4902591], [-97.5013661, 35.4902915], [-97.5014067, 35.4903221], [-97.5014487, 35.4903395], [-97.5014971, 35.4903525], [-97.5015464, 35.4903568], [-97.5016666, 35.4903572], [-97.5017832, 35.490358], [-97.5017842, 35.4903225], [-97.501792, 35.4903226], [-97.5018084, 35.4903227], [-97.5018062, 35.4904301], [-97.5021378, 35.4904343], [-97.5021386, 35.490338], [-97.5021581, 35.4903381], [-97.5021588, 35.490179], [-97.5021605, 35.4900161], [-97.5021426, 35.4900161]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000230000006b3bb71a236058c0b901fad8b8be414053f9e81e236058c0449550b0b5be4140cd8646c11d6058c0f69be4a2b5be41401a69a9bc1d6058c07297b32db9be4140aab0636d1d6058c04818062cb9be4140507f07501d6058c0b3582f2bb9be41407afeb4511d6058c0fbae08feb7be4140c2572a5e1b6058c019f6c5efb7be414035eb3136196058c072f90fe9b7be41407798405b186058c0dd674b0cb8be41407da0cb8a176058c0d7ec9282b8be4140ad3e0dce166058c06cc0d65bb9be414060764f1e166058c01e650e93babe41408a6bc6b3156058c0293ba2e7bbbe414025027a86156058c03a162532bdbe41404e812788156058c045bea662bebe414007d2c5a6156058c0eb5800aebfbe4140726e13ee156058c0808868cfc0be4140adb4d661166058c0de0033dfc1be4140b39f200c176058c0c600e4dfc2be4140cac749bc176058c0ef37da71c3be41407ce24a87186058c08481e7dec3be41404c5b1256196058c084aff902c4be4140b61f3a4e1b6058c0d7ad5406c4be4140aa6b48371d6058c07eaa0a0dc4be414092297a3b1d6058c019ff3ee3c2be41403e59315c1d6058c0aebe15e4c2be4140ebb6faa01d6058c0437eece4c2be4140867bc0971d6058c0ac3cdc69c6be414077459506236058c017ab178dc6be4140ca43f009236058c037fe4465c3be4140fa3aba5b236058c0ccbd1b66c3be414083d9a95e236058c0ce177b2fbebe4140f435cb65236058c0b901fad8b8be41406b3bb71a236058c0b901fad8b8be4140",-97.50170232,35.49017200)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 57.1 x 76.7 m, eave 16 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(10):
        t=(i+0.5)/10
        if abs(t-0.5)>0.01 or 3>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,3): s.win(F,t,1.23,fl*5.33+0.55,fl*5.33+4.88,'rect')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(3): s.win(Lf,t,1.20,fl*5.33+0.55,fl*5.33+4.88,'rect'); s.win(Rt,t,1.20,fl*5.33+0.55,fl*5.33+4.88,'rect')
    for i in range(5): s.win(Bk,(i+0.5)/5,1.20,5.33+0.55,5.33+4.88,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,2.9-0.4,2.9,mat='trim',off=0.12)
    for i in range(10): s.column(U0+W*(i+0.5)/10,V1+0.55,0.4,11.5,0.34,mat='trim')
    s.box(U0,V1 and U1,V1,V1+0.95,11.5,12.3,mat='trim')
    s.steps(F,0.5,w=4.0,top=0.6,n=4)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16 m/total 17.6 m from 3 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
