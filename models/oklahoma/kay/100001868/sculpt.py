#!/usr/bin/env python3
"""Roosevelt Elementary School (100001868), 815 E. Highland Ave., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1931 1-story concrete-frame U-shaped Roosevelt Elementary, buff brick, standing-seam metal central hipped roof + flat parapet sections, symmetrical south front 5 bays projecting ells, centered raised cast-stone entry arched transom fluted pilasters/finials, plaques (lettering not modelled), rear 2003 gym addition not modelled as historic.
MATCH: identity_held merged/too-big: only candidate score 17.8 dist 22.2 area 5493 merged school+gym+ancillary; historic U-plan modelled inside rect subset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.6deg from east; model rect u[-79.78,55.26] v[-39.51,49.63] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001868"; NAME='Roosevelt Elementary School'; GERS="dd4bc845-15d5-4429-8145-bd8ba6ac19d7"
ANG=88.57; EAVE=5.5; TOTAL=8.0
U0,U1,V0,V1=-79.78,55.26,-39.51,49.63
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.45, 0.36, 0.3, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-97.07335439,36.71052456)
FOOTPRINTS=[
 {'gersId': 'dd4bc845-15d5-4429-8145-bd8ba6ac19d7', 'version': 2, 'outline': [[-97.0739189, 36.7102606], [-97.0739327, 36.7098143], [-97.0738585, 36.709813], [-97.0738576, 36.7098487], [-97.0733254, 36.7098398], [-97.0733263, 36.709805], [-97.0732336, 36.7098035], [-97.073226, 36.7102273], [-97.0732253, 36.7102424], [-97.073127, 36.7102479], [-97.0731032, 36.7105385], [-97.0729109, 36.7105452], [-97.0729196, 36.710837], [-97.0730117, 36.7108396], [-97.0730099, 36.7109514], [-97.0729903, 36.7109511], [-97.0729906, 36.7109891], [-97.0731044, 36.7109912], [-97.0731054, 36.7109579], [-97.0732794, 36.7109595], [-97.0732831, 36.7108488], [-97.073419, 36.7108486], [-97.0734264, 36.7110261], [-97.0738626, 36.71103], [-97.073865, 36.7108509], [-97.073602, 36.7108474], [-97.0736107, 36.7108215], [-97.073101, 36.7108103], [-97.0731046, 36.7105816], [-97.073151, 36.7105828], [-97.0731683, 36.7102848], [-97.0734132, 36.710291], [-97.0734088, 36.7104036], [-97.0737626, 36.7104124], [-97.0737686, 36.7102569], [-97.0739189, 36.7102606]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000240000009a835616bb4458c09451c0d1e95a4240b8263850bb4458c0d75dea31db5a424006820019ba4458c048a30227db5a4240e8233a15ba4458c0d7cd7b52dc5a4240d5bd045db14458c01833d307dc5a4240f31bcb60b14458c0c6c4e6e3da5a4240f93dfbdbaf4458c00d8b51d7da5a4240e2cd1abcaf4458c0fa1c69bae85a4240592f2bb9af4458c0c41d1439e95a4240185dde1cae4458c0be463767e95a4240e94e0bb9ad4458c04206f2ecf25a424067c17a92aa4458c0362a2625f35a4240324ff8b6aa4458c0b4e4f1b4fc5a42406cee4339ac4458c0d259c1cafc5a42403132b731ac4458c0d0059a74005b424037db81dfab4458c012c71572005b424096fac3e0ab4458c0ff27dab0015b424066cc13bead4458c035df77c2015b42404e8a45c2ad4458c09aaa20ab005b42401d9e149cb04458c0e8a38cb8005b42405e7699abb04458c04f33ee17fd5a4240ecf99ae5b24458c025b44016fd5a42406faaa404b34458c01c0d3be7025b424071d9322aba4458c0c93cf207035b42406bd44334ba4458c084ea8b29fd5a4240e4ba29e5b54458c02bb92f0cfd5a4240af48a709b64458c097e5eb32fc5a42408313d1afad4458c07914f8d4fb5a4240fa8beabead4458c0d6917e56f45a4240dc2a8881ae4458c0d08c8f60f45a4240a7e617caae4458c0466cc19cea5a4240104647cdb24458c052d2c3d0ea5a424045cfd2bab24458c0f77a5281ee5a4240bfaac486b84458c0215624cbee5a4240301eef9fb84458c011a1b6b2e95a42409a835616bb4458c09451c0d1e95a4240",-97.07335439,36.71052456)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(-18,22,-22,-8,0,EAVE); s.walls(-18,22,8,22,0,EAVE); s.walls(8,22,-22,22,0,EAVE); s.roof_hip(8,22,-14,14,EAVE,TOTAL,5.0,over=0.4); s.box(-18,22,-22,-8,EAVE,EAVE+0.4,mat='roof'); s.box(-18,22,8,22,EAVE,EAVE+0.4,mat='roof'); s.walls(-21,-17,-4,4,0,6.4,mat='accent')
    [s.win(Lf,t,1.6,1.4,4.0) for t in (0.18,0.34,0.66,0.82)]; s.win(Lf,0.5,2.4,0.6,4.4,'arch'); [s.win(F,t,2.2,1.4,4.0) for t in (0.35,0.5,0.65,0.8)]; [s.win(Bk,t,2.2,1.4,4.0) for t in (0.35,0.5,0.65,0.8)]
    [s.column(-21.4,v,0.8,5.8,0.22,mat='trim') for v in (-3.2,3.2)]; s.box(-21.6,-17,-5,5,6.4,7.0,mat='trim'); s.steps(Lf,0.5,w=5,top=0.9,n=4); s.band(-18,22,-22,22,5.0,5.5,mat='trim',off=0.09)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 8.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
