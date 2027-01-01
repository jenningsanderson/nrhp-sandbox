#!/usr/bin/env python3
"""Casa Blanca (90000123), 103 W. Boyd, Norman.
Evidence: Casa Blanca: two-story Mission/Spanish Colonial Revival buff stucco, two perpendicular wings central entry at 45 degrees, hipped terra-cotta tile roofs, curvilinear mission parapet arched cutout, arched doorway balcony, double/triple arched casements blue wood trim, tile-capped chimneys. Photos viewed.
MATCH: Score 32.3 dist 7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.2m at 0.1deg, v depth 22.8m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90000123"; NAME='Casa Blanca'; GERS="27c72a18-b735-42fe-95b2-5bd96c09ff15"
ANG=0.07; EAVE=7.2; TOTAL=9.4; W=23.19; D=22.78
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.3, 0.4, 0.65, 1]; TEXTURE="stucco"
ANCHOR=(-97.44155928,35.21138360)
FOOTPRINTS=[{'gersId': '27c72a18-b735-42fe-95b2-5bd96c09ff15', 'version': 7, 'outline': [[-97.4416632, 35.2114204], [-97.4416655, 35.2112689], [-97.4415495, 35.2112689], [-97.4415495, 35.2113545], [-97.4415123, 35.2113788], [-97.4414116, 35.2113783], [-97.4414108, 35.2114751], [-97.4416082, 35.2114749], [-97.4416629, 35.2114326], [-97.4416632, 35.2114204]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000030f6b935445c58c087dadbd20f9b414060915f3f445c58c0b914fcdb0a9b41402b84d558425c58c0b914fcdb0a9b41402b84d558425c58c064ae0caa0d9b41400852cebc415c58c0ab88e4750e9b4140cd847016405c58c0c3cab2710e9b41407a861513405c58c08c35b79d119b41404f290a4f435c58c062b6099c119b4140d1d67734445c58c075273339109b414030f6b935445c58c087dadbd20f9b4140",-97.44155928,35.21138360)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.29,over=0.4)
    s.box(-2.8,2.8,D2-0.6,D2+1.5,0,8.8,mat='wall')
    # Stage 2: openings/features
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.3,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        s.win(Lf,t,1.0,1.0,3.3,'arch'); s.win(Rt,t,1.0,1.0,3.3,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,1.0,3.3,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        if abs(t-0.5)>0.08 or 4.3>3.5: s.win(F,t,1.15,4.3,6.6,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        s.win(Lf,t,1.0,4.3,6.6,'arch'); s.win(Rt,t,1.0,4.3,6.6,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,4.3,6.6,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,1.5,5.6,7.6,'arch')
    s.box(-2.0,2.0,D2+0.6,D2+2.0,3.7,3.95,mat='trim')
    s.rail(((-2.0,D2+1.95),(2.0,D2+1.95)),3.95,4.8,n=9)
    s.chimney(-W2*0.65,0,7.6,9.6,0.7); s.chimney(W2*0.65,-D2*0.4,7.6,9.6,0.7)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band; entry steps at central door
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
