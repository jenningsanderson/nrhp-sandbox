#!/usr/bin/env python3
"""Miami Marathon Oil Company Service Station (95000041), 331 S. Main St., Miami, Oklahoma.
Evidence: Section 7 + Photo 1 viewed: 1929 Miami Marathon Oil station, one-story square white glazed-brick Neoclassical Revival miniature Greek temple, moderately pitched front-gable roof, full-height pedimented portico/porte-cochere service bay on two white classical concrete columns on square pedestals/raised pump base, white disk in pediment, crown molding/boxed eaves, recessed five-panel entry flanked 24-light steel casements, side elevations two 12-light casements each, rear three doors.
MATCH: ASSUMPTIVE identity_held: nearest footprint 14.0m score 26.0 area 50.3m2 10.5x5.4m square station; rejected 230.0m2 footprint 14.6m north as larger neighbour/complex. Margin 0.6 - size/form convergence, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.7deg, modelled rect u[-5.2,5.3] v[-3.2,2.2] (footprint u[-5.2,5.3] v[-3.2,2.2]), eave 4.4m total 6.6m.
Held: identity_held low margin; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="95000041"; NAME='Miami Marathon Oil Company Service Station'; GERS="c1152f3a-2668-409d-aa24-1cc1d817486e"
ANG=-0.7; EAVE=4.4; TOTAL=6.6
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.55, 0.54, 0.5, 1]; TEXTURE="brick"
ANCHOR=(-94.877275,36.869725)
FOOTPRINTS=[{'gersId': 'c1152f3a-2668-409d-aa24-1cc1d817486e', 'version': 1, 'outline': [[-94.8773337, 36.8697347], [-94.8773342, 36.8696971], [-94.8772162, 36.869696], [-94.8772155, 36.869745], [-94.8772751, 36.8697455], [-94.8772752, 36.8697341], [-94.8773337, 36.8697347]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006f4b3f3c26b857c023597677536f4240642a583e26b857c089f60c3c526f42405fa16a4f24b857c023bbd232526f4240d6027b4c24b857c0056eddcd536f42401706764625b857c0ed2b0fd2536f4240e165e14625b857c0a6db6d72536f42406f4b3f3c26b857c023597677536f4240",-94.877275,36.869725)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-5.2,5.3,-3.2,2.2
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0+2.6,U1,V0,V1,0,EAVE)  # square station block, portico zone west in frame
    s.roof_gable(U0+2.6,U1,V0,V1,EAVE,TOTAL-0.5,axis='u',over=0.4)
    # Stage 2: openings/features
    s.win(L,0.5,1.1,0.25,2.8,'door')  # entry (L face approx, portico in front)
    s.win(L,0.2,1.25,0.9,2.9); s.win(L,0.8,1.25,0.9,2.9)
    for t in (0.32,0.68): s.win(F,t,1.15,0.9,2.9); s.win(B,t,1.15,0.9,2.9)
    for t in (0.25,0.5,0.75): s.win(R,t,1.0,0.2,2.7,'door')  # rear doors
    # Stage 3: materials/refinement
    s.roof_gable(U0-0.4,U0+3.0,V0-0.5,V1+0.5,4.55,TOTAL,axis='u',over=0.25)  # pedimented portico roof
    for v in (V0+0.55,V1-0.55):
        s.box(U0-0.15,U0+0.55,v-0.35,v+0.35,0,0.65,mat='trim'); s.column(U0+0.2,v,0.65,4.6,0.27,mat='trim')  # classical columns on pedestals
    s.box(U0-0.5,U0+2.8,V0-0.6,V1+0.6,0,0.28,mat='trim')  # raised pump base
    s.win(((U0-0.4,V0-0.5),(U0-0.4,V1+0.5)),0.5,0.85,5.15,6.0,'disc')  # pediment disk
    s.band(U0+2.6,U1,V0,V1,4.05,4.4,mat='trim',off=0.1)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; entry steps at central door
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
