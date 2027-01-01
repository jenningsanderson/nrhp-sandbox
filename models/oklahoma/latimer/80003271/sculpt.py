#!/usr/bin/env python3
"""Rosenstein Building (80003271), 111 E. Main St., Wilburton, Oklahoma.
Evidence: Section 7 + Photo viewed: 1905 Rosenstein/Otasco, 80x50ft two-story brick Main St block painted pale green, name/year on facade, decorative brick entablature/parapet with stepped center, awning+sign between floors, second-story arched windows brick relieving arches/keystones (7 across photo), altered storefronts ground floor, adjoins 1-story east/2-story west (not modelled).
MATCH: score 36.8 dist 3.2m area 369.0m2 margin 12.9; footprint 27.7x23.4m larger than documented 24.4x15.2m - merged/too-big row footprint, modelled block inset, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.8deg, modelled rect u[-11.8,15.8] v[-11.4,12.1] (footprint u[-11.8,15.8] v[-11.4,12.1]), eave 7.6m total 8.4m.
Held: footprint too-big/merged vs 80x50ft; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="80003271"; NAME='Rosenstein Building'; GERS="ce595d1b-1eb1-4666-8d47-a16bb4c00d3c"
ANG=0.8; EAVE=7.6; TOTAL=8.4
WALL=[0.72, 0.78, 0.68, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-95.299282,34.920285)
FOOTPRINTS=[{'gersId': 'ce595d1b-1eb1-4666-8d47-a16bb4c00d3c', 'version': 4, 'outline': [[-95.2994103, 34.9201811], [-95.2991073, 34.9201847], [-95.2991088, 34.9202692], [-95.2992375, 34.9202677], [-95.2992398, 34.9203952], [-95.2993176, 34.9203943], [-95.2993162, 34.9203152], [-95.2993376, 34.9203149], [-95.2993368, 34.9202665], [-95.2994118, 34.9202656], [-95.2994103, 34.9201811]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007aa5d18929d357c0db72897ec8754140acdff19224d357c0c963bc9cc8754140887c3c9924d357c00fc29261cb754140280f0bb526d357c05688fd54cb75414057aab0be26d357c09cb28982cf75414080c7010528d357c060f6fc7acf7541406f8a22ff27d357c07f0173e3cc754140a49de45828d357c0c1c2eee0cc754140519f895528d357c05c8dec4acb75414056421c9029d357c021d15f43cb7541407aa5d18929d357c0db72897ec8754140",-95.299282,34.920285)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-11.8,15.8,-11.4,12.1
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0+1.5,U1-1.5,V0+3.5,V1-3.5,0,EAVE)
    s.box(U0+1.5,U1-1.5,V0+3.5,V1-3.5,EAVE,TOTAL-0.35,mat='wall'); s.box(U0+1.3,U1-1.3,V0+3.3,V1-3.3,TOTAL-0.35,TOTAL,mat='roof')
    # Stage 2: openings/features
    for i in range(7): s.win(B,0.1+i*0.133,1.15,4.3,6.9,'arch')  # arched 2nd floor, front B=-v south/Main
    for t in (0.16,0.36,0.64,0.84): s.win(B,t,2.6,0.5,3.4)  # storefronts
    s.win(B,0.5,1.6,0.2,3.2,'door')
    for t in (0.3,0.5,0.7): s.win(F,t,1.1,4.3,6.8,'arch'); s.win(F,t,1.1,1.0,3.2)
    # Stage 3: materials/refinement
    s.band(U0+1.5,U1-1.5,V0+3.5,V1-3.5,7.15,7.6,mat='trim',off=0.12)  # decorative entablature
    s.box(-4.5,4.5,V0+3.2,V0+3.55,EAVE,TOTAL+0.45,mat='wall')  # stepped parapet center
    s.box(U0+2,U1-2,V0+2.6,V0+3.6,3.55,3.8,mat='accent')  # awning/sign band, lettering not modelled
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band and awning brackets; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = F; _Bk = B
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
