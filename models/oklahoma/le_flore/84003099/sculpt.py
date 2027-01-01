#!/usr/bin/env python3
"""LeFlore County Courthouse (84003099), Courthouse Sq., Poteau.
Evidence read/viewed: Section 7 + photo: 1926 three-story rectangular yellow brick courthouse, brick pilasters separating large window bays on front, crossbar-ornamented top lights, projecting cornice + low brick parapet with 'LeFlore County Court House' lettering, wide four shallow steps to front entrance. Photo: 7 large bays.
MATCH: score 90 point-in-footprint but footprint 4697.5m2 / 141.7x47.6m extents is merged courthouse-square complex; modelled historic block only (36x18m from photo bays), footprintProblem merged, identity_held for placement within complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 36.0m at -127.9deg, v depth 18.0m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003099"; NAME='LeFlore County Courthouse'; GERS="5422627b-15a8-4826-8d54-5cf1e2e70ffb"
ANG=-127.9; EAVE=10.5; TOTAL=11.3; W=36.0; D=18.0
WALL=[0.72, 0.58, 0.4, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-94.62418215,35.05452767)
FOOTPRINTS=[
 {'gersId': '5422627b-15a8-4826-8d54-5cf1e2e70ffb', 'version': 4, 'outline': [[-94.6247174, 35.0543323], [-94.6246984, 35.0543098], [-94.6247918, 35.0542108], [-94.6245346, 35.0539063], [-94.6244764, 35.053968], [-94.6244327, 35.0539404], [-94.6241607, 35.0542287], [-94.6243555, 35.0543519], [-94.6243132, 35.0543968], [-94.6243335, 35.0544208], [-94.6243129, 35.0544325], [-94.6242029, 35.054363], [-94.6240934, 35.054479], [-94.6240296, 35.0544386], [-94.6240062, 35.0544634], [-94.6239592, 35.0544336], [-94.623871, 35.0545271], [-94.6239909, 35.054603], [-94.6238677, 35.0547336], [-94.6238106, 35.0546975], [-94.6236268, 35.0548922], [-94.623658, 35.054912], [-94.623625, 35.0549469], [-94.6238552, 35.0550924], [-94.6238785, 35.0550677], [-94.6239222, 35.0550953], [-94.6241091, 35.0548973], [-94.6240728, 35.0548743], [-94.6243822, 35.0545466], [-94.6244008, 35.0545584], [-94.6246223, 35.054433], [-94.6247174, 35.0543323]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000200000007f8fb05efba757c0e8ce5d5cf48641404477ff0efba757c0186d9f9ff3864140c6f3be96fca757c0858b2661f08641401c8ef85ff8a757c031c6d166e6864140edc7dc6bf7a757c0e883656ce8864140644392b4f6a757c072f7de84e7864140b47cb83ff2a757c097804ef7f0864140f964c570f5a757c0dc7cc800f5864140831d5abff4a757c0e7806e79f686414006137f14f5a757c0701cc242f786414024fe17bef4a757c075abe7a4f78641406064b8f0f2a757c0658ee55df586414091a97125f1a757c0cea8f92af98641401aefd819f0a757c0ec5113d8f78641401460b3b7efa757c01cea1ca8f8864140748291f2eea757c0dbe621aef78641400f7ba180eda757c0749f77befa8641401a208777efa757c0baa1293bfd864140f821ca72eda757c005ffb682018741407b794b83eca757c024d6e253008741402fba6180e9a757c01ae725b506874140e2783e03eaa757c038143e5b07874140f4fdd478e9a757c01f42018008874140215c5c3eeda757c00b218c440d8741405d8b16a0eda757c0714859750c874140e50f6157eea757c0e7d4df5c0d874140b4684b67f1a757c0c111eedf06874140ae940acff0a757c009f2fd1e06874140174dc2e0f5a757c0d38d0b62fb86414029e6c52ef6a757c06ddc07c5fb8641408cb6cfcff9a757c05e6919a9f78641407f8fb05efba757c0e8ce5d5cf4864140",-94.62418215,35.05452767)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.3,EAVE,mat='roof')  # flat roof
    s.band(-W2,W2,-D2,D2,EAVE-0.15,TOTAL,mat='wall',off=0.1)  # parapet
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,4.45,6.55,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,4.45,6.55,'rect'); s.win(Rt,t,0.95,4.45,6.55,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,4.45,6.55,'rect')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,7.95,10.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,7.95,10.05,'rect'); s.win(Rt,t,0.95,7.95,10.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,7.95,10.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    for i in range(8): s.box(-W2+i*(W/7)-0.35,-W2+i*(W/7)+0.35,-D2-0.18,-D2,0.6,10.2,mat='wall')  # brick pilasters
    s.box(-9,9,-D2-0.1,-D2,9.7,10.35,mat='accent')  # parapet lettering band, lettering not modelled
    s.steps(F,0.5,w=6.0,top=0.6,n=4)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 11.3m from nomination stories/dimensions + photo proportion; Overture height 7.05214786529541 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
