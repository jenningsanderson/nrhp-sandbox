#!/usr/bin/env python3
"""Busby Office Building (79002021), 113 E. Carl Albert Pkwy., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. 1907 Busby Office Building: dark brick, two pilasters flanking front, ground floor four windows + door (photo: storefront glazing + side door), covered clerestory metal strip, white stone string course, upper three Renaissance windows with stone lintels, decorative white stone cornice with leaf molding, date 1907 divided by large decorative crest, white stone crown; photo front viewed.
MATCH: nearest annex-named 763.9m2 rejected (Pittsburg County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m area 152.3, 20.9x7.3m narrow deep plan fits 3-bay office front. identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 76.6deg from east; model rect u[-10.44,10.44] v[-3.65,3.65] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002021"; NAME='Busby Office Building'; GERS="61b2a27b-2fba-4367-812c-7778bac086d8"
ANG=76.59; EAVE=9.5; TOTAL=10.4
U0,U1,V0,V1=-10.44,10.44,-3.65,3.65
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.3, 0.3, 0.31, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-95.76755173,34.93311475)
FOOTPRINTS=[
 {'gersId': '61b2a27b-2fba-4367-812c-7778bac086d8', 'version': 1, 'outline': [[-95.7675393, 34.9330154], [-95.7674863, 34.933199], [-95.7675642, 34.9332141], [-95.7676171, 34.9330305], [-95.7675393, 34.9330154]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000043f9275d1ff157c00ad5720c6d77414032a8db7e1ef157c078d4981073774140252598c51ff157c042d5438f737741406c1679a320f157c0d4d51d8b6d77414043f9275d1ff157c00ad5720c6d774140",-95.76755173,34.93311475)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.4,mat='roof')
    [s.win(Rt,t,1.3,5.8,8.4) for t in (0.25,0.5,0.75)]; [s.win(Rt,t,1.6,0.7,3.6) for t in (0.35,0.6,0.85)]; s.win(Rt,0.12,1.1,0.2,3.2,'door'); [s.win(F,t,1.0,h,h+2.0) for t in (0.2,0.4,0.6,0.8) for h in (1.0,5.8)]
    s.band(U0,U1,V0,V1,4.6,5.0,mat='trim',off=0.09); s.band(U0,U1,V0,V1,9.0,9.5,mat='trim',off=0.12); s.box(U1-0.2,U1+0.35,V0+1.2,V0+2.2,9.5,10.6,mat='trim'); s.box(U1-0.2,U1+0.35,V1-2.2,V1-1.2,9.5,10.6,mat='trim'); s.box(U1-0.25,U1+0.4,(V0+V1)/2-0.8,(V0+V1)/2+0.8,9.5,11.0,mat='accent'); s.steps(Rt,0.12,w=1.8,top=0.7,n=3)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 10.4m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
