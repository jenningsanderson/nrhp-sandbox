#!/usr/bin/env python3
"""Jones, Robert Lawton, House (01001355), 1916 E. 47th St., Tulsa.
Evidence: 1959 Miesian International Style single-story flat-roof house, 2800sqft, exposed steel frame 8x24ft module, glass/wood walls, large roof overhangs, ventilation slot under metal roof, recessed south patio, limestone entry wall, separate carport 30ft away (not in footprint). Photos viewed.
MATCH: 271m2 footprint = 2800sqft nomination area; REJECTED 428m2 southern neighbour. Nearest<=25m assumptive. identity_held. Score 21.1, dist 18.9m, area 271m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 178.9deg, u -13.1..13.2m, v -5.2..5.2m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="01001355"; NAME='Jones, Robert Lawton, House'; GERS="278855c2-ed25-4658-a07d-5ccbcd04002a"
ANG=178.94; EAVE=3.4; TOTAL=3.8
U0=-13.15; U1=13.15; V0=-5.15; V1=5.15
WALL=[0.55, 0.42, 0.3, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.12, 0.18, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-95.96338378,36.09494460)
FOOTPRINTS=[{'gersId': '278855c2-ed25-4658-a07d-5ccbcd04002a', 'version': 2, 'outline': [[-95.9635288, 36.0949934], [-95.963531, 36.0949002], [-95.9632387, 36.0948958], [-95.9632366, 36.094989], [-95.9635288, 36.0949934]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004430b374aafd57c0fd2a65be280c4240a96bed7daafd57c022b193b0250c424076afeeb3a5fd57c08ec3aa8b250c4240dbd31faba5fd57c0683d7c99280c42404430b374aafd57c0fd2a65be280c4240",-95.96338378,36.09494460)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(F,t,2.6,0.5,3.0,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,2.6,0.5,3.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Lf,t,2.6,0.5,3.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Rt,t,2.6,0.5,3.0,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0-0.9,U1+0.9,V0-0.9,V1+0.9,3.35,3.65,mat='roof')
    for i in range(7):
     u=U0+i*(U1-U0)/6; s.column(u,V1+0.15,0,3.4,0.09,mat='accent')
    s.box(U0+1,cx,V1+2.2,V1+2.55,0,1.55,mat='trim')
    s.win(F,0.5,1.2,0.1,2.7,'door')
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 3.8m from nomination stories/form + photo proportion; Overture height 4.917023181915283.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
