#!/usr/bin/env python3
"""Beck, I.W.W., Building (99001086), 146 W. Cooweescoowee Ave., Oologah.
Evidence: I.W.W. Beck Building 1907, 1-story native limestone 26ft wide x80ft deep +22ft shed, decorative pressed-metal facade/cornice faux stone courses, limestone piers, recessed entry flanked display windows, transom band, striped awning in photos p1/p3, lettering not modelled.
Match: score36 dist4m area1320 margin2.3; merged row footprint, depth ~34m matches 102ft, width merged, identity_held merged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 52.6m at 14.2deg, v depth 38.97m, front facade at +v, centre offset (2.81,-7.17).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001086"; NAME='Beck, I.W.W., Building'; GERS="ea0c86ae-c68f-48a2-92e8-f07520f57e10"
ANG=14.2; EAVE=4.6; TOTAL=5.4; W=52.6; D=38.97; CU=2.81; CV=-7.17
WALL=[0.7, 0.62, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-95.70930811,36.44751439)
FOOTPRINTS=[{"gersId": "ea0c86ae-c68f-48a2-92e8-f07520f57e10", "version": 4, "outline": [[-95.7094855, 36.447373], [-95.7094872, 36.4473537], [-95.7089961, 36.447326], [-95.7089768, 36.4475472], [-95.7091744, 36.4475583], [-95.709168, 36.4476313], [-95.7092765, 36.4476374], [-95.7092789, 36.4476095], [-95.709392, 36.4476158], [-95.7093961, 36.4475686], [-95.7095242, 36.4475758], [-95.7095416, 36.4473761], [-95.7094855, 36.447373]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001edfde3568ed57c0840eba84433942408f3b003d68ed57c04f9fd3e242394240759f2d3160ed57c0435376fa41394240db673ae05fed57c04cb5053a4939424044ca051d63ed57c0d4c6229749394240aad72d0263ed57c03e1581fb4b39424091d442c964ed57c0b5bbac2e4c3942408bcf53d364ed57c080f0a1444b394240d102b4ad66ed57c021167b794b3942403d5ae6be66ed57c0b6db89ed493942401eae30d868ed57c093bdef294a394240b2c92b2169ed57c08a41bb9e433942401edfde3568ed57c0840eba8443394240",-95.70930811,36.44751439)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]:  # front floor 1
        if abs(t-0.5)>0.6/11: s.win(F,t,2.2,0.35,4.05)
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Lf,t,0.95,0.35,4.05); s.win(Rt,t,0.95,0.35,4.05)  # sides floor 1
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Bk,t,0.95,0.35,4.05)  # rear floor 1
    s.win(F,0.5,1.7,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,5.25,5.75,mat="trim",off=0.1)  # parapet coping
    s.box(U0+0.4,U1-0.4,V1,V1+1.55,2.85,3.12,mat="accent")  # storefront awning
    for i in range(9): s.box(U0+0.4+(W-0.8)*i/9,U0+0.4+(W-0.8)*(i+0.5)/9,V1+1.5,V1+1.58,2.45,3.12,mat="trim")  # awning stripes
    s.box(CU-7.00,CU+7.00,V1,V1+0.22,3.55,4.3,mat="accent")  # sign/frieze band, lettering not modelled
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band and awning brackets; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
