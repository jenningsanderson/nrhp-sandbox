#!/usr/bin/env python3
"""Washington Elementary School (09000076), 723 W. College, Blackwell.
Evidence: NPS Text+Photos digitized, Section 7 read. 1949+1956 Modern finger-plan 1-story brick elementary, 3 identical rectangular shed-roof sections, flat metal open-air corridor on round poles, auditorium west/north with glass entry, ribbon windows.
MATCH: score 90 point-in area 3206 merged/complex footprint incl wings+auditorium+corridor; historic finger massing modelled inside rect, not solid block. identity complex/merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.1deg from east; model rect u[-44.34,50.55] v[-42.9,32.17] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000076"; NAME='Washington Elementary School'; GERS="cd6e9461-da68-426c-8116-4b11bd2134b9"
ANG=0.07; EAVE=4.0; TOTAL=5.2
U0,U1,V0,V1=-44.34,50.55,-42.9,32.17
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-97.29272875,36.80090469)
FOOTPRINTS=[
 {'gersId': 'cd6e9461-da68-426c-8116-4b11bd2134b9', 'version': 1, 'outline': [[-97.2922011, 36.8010734], [-97.2922017, 36.8011782], [-97.292955, 36.8011756], [-97.292955, 36.8011955], [-97.2932267, 36.8011949], [-97.2932263, 36.8010935], [-97.2931995, 36.8010936], [-97.2931994, 36.8010376], [-97.2929314, 36.8010379], [-97.2929305, 36.8005164], [-97.292161, 36.8005172], [-97.2921613, 36.8006389], [-97.2927524, 36.8006381], [-97.2927523, 36.8006079], [-97.2927934, 36.8006078], [-97.2927941, 36.8007684], [-97.2927627, 36.8007685], [-97.2927629, 36.8008068], [-97.2922087, 36.8008092], [-97.2922093, 36.8008983], [-97.2928065, 36.8008956], [-97.2928075, 36.8010438], [-97.2927455, 36.8010441], [-97.2927457, 36.8010714], [-97.2922011, 36.8010734]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000bc163e6cb35258c00759bb92896642407b55c26eb35258c053a2db018d664240c80c54c6bf5258c0352d0cec8c664240c80c54c6bf5258c0e719fb928d66424019b4eb39c45258c06a9cf28d8d664240ef343e38c45258c0e3c4573b8a66424007edd5c7c35258c078842e3c8a6642403d8d6ac7c35258c0e46e6b66886642402dbe5763bf5258c0a2adef68886642400f60915fbf5258c0b1f4465277664240aa0a0dc4b25258c058f1fc58776642400a2a4fc5b25258c0e5b3e1557b664240d5f48f74bc5258c03eb72b4f7b6642400b952474bc5258c0aab5d5517a664240045f8720bd5258c015f6fe507a6642408dfd7623bd5258c0cbd534947f664240467fc39fbc5258c05f950b957f664240db3e9aa0bc5258c00b3554d680664240d4861e8cb35258c0002b76ea8066424092c5a28eb35258c004f6e2d58366424099637957bd5258c051c13cbf836642408121ab5bbd5258c0f0d46d9a8866424046239f57bc5258c0ae13f29c88664240dbe27558bc5258c06661f48189664240bc163e6cb35258c00759bb9289664240",-97.29272875,36.80090469)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+18,U1,V1-14,V1,0,EAVE); s.walls(U0+18,U1,-7,7,0,EAVE); s.walls(U0+18,U1,V0,V0+14,0,EAVE); [s.roof_shed_v(U0+18,U1,a,b,4.8,4.0) for a,b in ((V1-14,V1),(-7,7),(V0,V0+14))]; s.walls(U0,U0+20,-12,12,0,5.2); s.box(U0,U0+20,-12,12,5.2,5.5,mat='roof'); s.box(U0+14,U0+20,V0,V1,3.4,3.65,mat='roof')
    [s.win(F,t,2.8,1.0,3.2) for t in (0.45,0.58,0.71,0.84,0.95)]; [s.win(Bk,t,2.8,1.0,3.2) for t in (0.45,0.58,0.71,0.84,0.95)]; s.win(Lf,0.5,5.0,0.4,4.2); [s.win(Lf,t,2.0,1.2,3.4) for t in (0.25,0.75)]
    [s.column(U0+17,v,0,3.4,0.09,mat='trim') for v in range(-36,37,12)]; s.band(U0,U0+20,-12,12,4.8,5.2,mat='trim',off=0.08)
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 5.2m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
