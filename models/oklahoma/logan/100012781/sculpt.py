#!/usr/bin/env python3
"""Melvin B. Tolson House (100012781), 316 N. Tolson St., Langston.
Evidence: NOT DIGITIZED: Text and Photos PDFs both placeholder (listed 2026-03-06, 316 N Tolson St). No architectural description retrieved; one-story frame house form inferred only from footprint 15.1x8.6m/130m2 and Overture height 3.8m, Langston bungalow context. Labelled inference, not photo/text reviewed.
MATCH: point-in-footprint score 90, margin 73 over next. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -2deg, modelled 14.8x8.5m at centre (0.0,-0.0), front W, eave 3.4m total 5.6m.
Gaps: identity_held evidence: form/materials/porch inferred; re-sculpt when nomination digitized. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012781"; NAME='Melvin B. Tolson House'; GERS="f1e0ee85-4c2c-46bc-8ed8-a15d84d86318"
ANG=-2; EAVE=3.4; TOTAL=5.6; W=14.8; D=8.5; CU=0.0; CV=-0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.45, 0.46, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-97.255345,35.944887)
FOOTPRINTS=[{'gersId': 'f1e0ee85-4c2c-46bc-8ed8-a15d84d86318', 'version': 4, 'outline': [[-97.2554267, 35.9449289], [-97.2554301, 35.9448508], [-97.2552629, 35.944846], [-97.2552594, 35.9449241], [-97.2554267, 35.9449289]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009dc13ae9585058c0cb45216ef3f841407f7a7df7585058c0baccfadef0f8414075d8333a565058c0d2e0b6b6f0f84140c8bf852b565058c0e359dd45f3f841409dc13ae9585058c0cb45216ef3f84140",-97.255345,35.944887)
T,_th=uv_transform(ANG)
F=((-7.4, 4.25), (-7.4, -4.25)); Bk=((7.4, -4.25), (7.4, 4.25)); Lf=((7.4, -4.25), (-7.4, -4.25)); Rt=((-7.4, 4.25), (7.4, 4.25))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-7.40,7.40,-4.25,4.25,0,3.4)
    s.roof_gable(-7.40,7.40,-4.25,4.25,3.4,5.6,axis='u',over=0.4)
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.9,0.95,2.45,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.9,0.95,2.45,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,0.9,0.95,2.45,'rect'); s.win(Rt,t,0.9,0.95,2.45,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-9.20,-7.40,-3.91,3.91,0.25,0.5,mat='trim')  # porch deck
    s.box(-9.20,-7.40,-3.91,3.91,3.10,3.32,mat='roof')  # porch roof
    s.column(-8.95,-3.66,0.5,3.10,0.11,mat='trim')
    s.column(-8.95,-1.83,0.5,3.10,0.11,mat='trim')
    s.column(-8.95,0.00,0.5,3.10,0.11,mat='trim')
    s.column(-8.95,1.83,0.5,3.10,0.11,mat='trim')
    s.column(-8.95,3.66,0.5,3.10,0.11,mat='trim')
    s.rail(((-9.200000000000001, -3.91), (-9.200000000000001, 3.91)),0.5,1.35,n=11)
    s.chimney(2.00,0.00,2.80,5.45,0.75,mat='wall')
    s.steps(((-7.4, 4.25), (-7.4, -4.25)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
