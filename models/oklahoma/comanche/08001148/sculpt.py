#!/usr/bin/env python3
"""Douglass School (08001148), 102 E. Gore Blvd., Lawton.
Evidence: Large complex one-story polychromatic brick school, multiple connected additions 1931-1958, ribbon paired windows with concrete sills, hipped asphalt roofs pre-1958, side-gabled 1930s gym, flat/hipped-membrane 1958 auditorium/gym taller at rear, pedimented/inset entries with flat porch roofs on metal poles+brick piers, two brick chimneys. Section 7 read; Photos viewed.
MATCH: score 90 point-in-footprint, margin 82.1; footprint is whole merged school complex (6656.7m2), identity confident but complex/merged. Chosen GERS 3dfffe8b-feb8-47d6-a1ea-56ad56f0197c v2, score 90.0, dist 0.0m, area 6656.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.38529621764707, 34.60966008529412), never NRHP point [-98.38518544499999, 34.60961864700005].
Frame: u width 96.6m at 0.2deg, v depth 107.03m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08001148"; NAME='Douglass School'; GERS="3dfffe8b-feb8-47d6-a1ea-56ad56f0197c"
ANG=0.20; EAVE=4.2; TOTAL=5.9; W=96.6; D=107.03
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-98.38529621764707, 34.60966008529412)
FOOTPRINTS=[{'gersId': '3dfffe8b-feb8-47d6-a1ea-56ad56f0197c', 'version': 2, 'outline': [[-98.3854051, 34.6100378], [-98.3856038, 34.6100378], [-98.3856037, 34.6098275], [-98.3856985, 34.6098274], [-98.3856984, 34.609716], [-98.3855992, 34.6097161], [-98.3855989, 34.6095167], [-98.3856379, 34.6095167], [-98.3856378, 34.609484], [-98.3855986, 34.6094841], [-98.3855971, 34.6091144], [-98.3846416, 34.6091171], [-98.3846423, 34.6092633], [-98.3854098, 34.609261], [-98.3854119, 34.609709], [-98.3853072, 34.6097093], [-98.3853063, 34.6095171], [-98.3853377, 34.609517], [-98.385337, 34.6093716], [-98.3852276, 34.609372], [-98.3852286, 34.6095658], [-98.3851563, 34.609566], [-98.3851553, 34.6093628], [-98.3847673, 34.6093641], [-98.3847708, 34.610085], [-98.3849484, 34.6100845], [-98.3849484, 34.6100721], [-98.3851495, 34.6100719], [-98.3851492, 34.6097822], [-98.3852214, 34.6097822], [-98.3852215, 34.6099502], [-98.3853247, 34.6099502], [-98.3853246, 34.609845], [-98.385405, 34.609845], [-98.3854051, 34.6100378]]}]
PRISM=[(-21.31, 48.5), (-39.51, 48.56), (-39.58, 25.31), (-48.27, 25.33), (-48.3, 13.02), (-39.21, 13.0), (-39.26, -9.05), (-42.83, -9.03), (-42.83, -12.65), (-39.24, -12.65), (-39.24, -53.52), (48.3, -53.52), (48.29, -37.35), (-22.03, -37.37), (-22.05, 12.15), (-12.46, 12.15), (-12.45, -9.09), (-15.33, -9.09), (-15.32, -25.17), (-5.29, -25.16), (-5.31, -3.73), (1.31, -3.73), (1.33, -26.2), (36.88, -26.17), (36.83, 53.52), (20.55, 53.52), (20.55, 52.15), (2.13, 52.19), (2.04, 20.16), (-4.57, 20.19), (-4.52, 38.76), (-13.97, 38.79), (-14.0, 27.16), (-21.37, 27.18)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000230000008b0d277aaa9858c07229f8b7154e4140a78d8fbbad9858c07229f8b7154e4140dd2d24bbad9858c0c959d8d30e4e414071e7c248af9858c0349a01d30e4e4140a6875748af9858c089ec832c0b4e4140485744a8ad9858c01eac5a2d0b4e4140e93702a7ad9858c0d46eaaa4044e41404826964aae9858c0d46eaaa4044e41407dc62a4aae9858c0b7b75b92034e41408918c0a5ad9858c04c773293034e4140ad7b759fad9858c0e7c2ed75f74d4140972bcdf79d9858c099f7938cf74d414020cabcfa9d9858c09713fe56fc4d4140b5a3dd8daa9858c037ddb243fc4d41404f7fac96aa9858c0d789cbf10a4e414074ba87dfa89858c095c84ff40a4e4140565cc1dba89858c0276d05a8044e41409dda745fa99858c092ad2ea7044e4140153c855ca99858c03c8e7ae3ff4d41400fe1a991a79858c08f8cd5e6ff4d4140f89edb95a79858c04ae18b40064e41404c169c66a69858c074603942064e414063586a62a69858c012b3a899ff4d41407e840607a09858c0a16d90a4ff4d41402b9db415a09858c0dc63e943174e414071299dfea29858c0f4a5b73f174e414071299dfea29858c0dcd9b2d7164e414087a4164aa69858c0b35a05d6164e41402885d448a69858c06a57d7570d4e41400aaea877a79858c06a57d7570d4e4140d40d1478a79858c0269820d9124e4140d335ee28a99858c0269820d9124e414009d68228a99858c08750a5660f4e4140c1adbb79aa9858c08750a5660f4e41408b0d277aaa9858c07229f8b7154e4140",-98.38529621764707,34.60966008529412)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=11.472,-6.710
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,27.05,over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(14): s.win(F,(i+1)/(14+1),1.5,1.2,3.4,'rect')
    for i in range(12):
        s.win(Lf,(i+1)/(12+1),1.5,1.2,3.4,'rect'); s.win(Rt,(i+1)/(12+1),1.5,1.2,3.4,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.win(F,0.5,2.4,0.2,3.2,'door'); s.box(-3,3,D2,D2+2.2,3.3,3.55,mat='roof')
    for u in (-2.6,2.6): s.column(u,D2+2.0,0,3.3,0.09,mat='trim')
    s.box(-W*0.28,W*0.05,-D2,-D2+16,4.2,6.4,mat='wall'); s.roof_hip(-W*0.28,W*0.05,-D2,-D2+16,6.4,7.6,4.0)
    s.chimney(W*0.22,D*0.18,4.4,6.6,0.9); s.chimney(-W*0.34,-D*0.25,5.0,7.8,1.2)
    s.band(-W2,W2,-D2,D2,0.55,0.8,mat='trim',off=0.07)
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.9m from nomination form, story count and photo proportion; Overture height 4.519287586212158 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
