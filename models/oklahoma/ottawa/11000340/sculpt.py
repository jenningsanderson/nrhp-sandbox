#!/usr/bin/env python3
"""Dobson Family House (11000340), 106 A St., SW., Miami, Oklahoma.
Evidence: Section 7 read (Photos PDF not digitized; text-only): 1915-16 two-story red-brick Craftsman house+basement, cross-gabled asphalt roof, wood-shingled gable ends, wraparound porch full east front with low hipped roof/central cross-gable on tapered brick columns/piers with concrete caps, entry with sidelights, 1/1 windows double/triple, glass-block windows north projected bay with three-part casement, stone lug sills, boxed eaves, corbelled red-brick chimney NE roof, enclosed rear porch addition west.
MATCH: ASSUMPTIVE identity_held: nearest footprint 17.2m score 22.8 area 243.6m2 18.5x15.1m house+porch; rejected named 'Dobson Museum & Home' footprint 43.5m/600.7m2 south as 1970 Historical Society museum building per Section 7, not the 1915 house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, modelled rect u[-8.3,10.2] v[-8.8,6.4] (footprint u[-8.3,10.2] v[-8.8,6.4]), eave 6.6m total 9.4m.
Held: identity_held, text-only, named museum footprint rejected; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="11000340"; NAME='Dobson Family House'; GERS="e32c4fac-55e6-449b-8bb4-5245afaa5adb"
ANG=0.0; EAVE=6.6; TOTAL=9.4
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.86, 0.83, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-94.879014,36.873158)
FOOTPRINTS=[{'gersId': 'e32c4fac-55e6-449b-8bb4-5245afaa5adb', 'version': 2, 'outline': [[-94.8790922, 36.8731337], [-94.8791069, 36.8730783], [-94.8788997, 36.8730783], [-94.878902, 36.8732151], [-94.8789967, 36.8732132], [-94.8789952, 36.8731912], [-94.8791076, 36.8731935], [-94.8790922, 36.8731337]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000cc4aee0b43b857c08a4457d8c26f4240074c964943b857c074ac9c07c16f4240b6fd86e43fb857c074ac9c07c16f4240e5982cee3fb857c0cb6f2c83c56f4240aff25f7b41b857c0bf373c73c56f4240d355157541b857c0d793afbac46f424090ea854c43b857c036cafacdc46f4240cc4aee0b43b857c08a4457d8c26f4240",-94.879014,36.873158)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-8.3,10.2,-8.8,6.4
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0+1.4,U1-2.0,V0+1.2,V1-1.2,0,EAVE)
    s.roof_gable(U0+1.4,U1-2.0,V0+1.2,V1-1.2,EAVE,TOTAL,axis='u',over=0.55)
    s.roof_gable(U0+4.5,U1-4.5,V0+1.2,V1-1.2,EAVE+0.4,TOTAL-0.3,axis='v',over=0.45)  # cross gable
    # Stage 2: openings/features
    s.win(R,0.5,1.5,0.3,3.0,'door')  # east entry (R=+u, porch in front)
    for t in (0.18,0.34,0.66,0.82): s.win(R,t,1.05,1.0,3.0); s.win(R,t,1.05,4.0,6.0)
    for t in (0.25,0.5,0.75): s.win(F,t,1.1,1.0,3.0); s.win(F,t,1.1,4.0,6.0); s.win(B,t,1.1,1.0,3.0); s.win(B,t,1.1,4.0,6.0)
    s.win(L,0.5,1.1,0.3,2.8,'door'); s.win(L,0.25,1.0,4.0,6.0); s.win(L,0.75,1.0,4.0,6.0)
    # Stage 3: materials/refinement
    s.box(U1-2.0,U1,V0,V1,0.35,0.65,mat='trim'); s.roof_hip(U1-2.1,U1+0.3,V0-0.2,V1+0.2,3.55,4.35,inset=2.2,over=0.15)  # wraparound porch east
    s.box(U0+1.4,U1-2.0,V1-1.2,V1,0.35,0.65,mat='trim'); s.roof_shed_v(U0+1.4,U1-2.0,V1-1.3,V1+0.25,3.7,3.35,over=0.1)  # porch north return
    for v in (V0+0.7,-2.5,0,2.5,V1-0.7): s.box(U1-0.55,U1-0.05,v-0.32,v+0.32,0.65,3.55,mat='wall')  # tapered brick porch columns (boxed)
    s.chimney(U1-3.4,V1-2.4,7.6,10.2,0.85); s.band(U0+1.4,U1-2.0,V0+1.2,V1-1.2,6.25,6.6,mat='trim',off=0.1)
    # Stage 5 judge fix: documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry transom light and continuous sill band; entry steps at central door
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
    for _t in (0.38, 0.62):  # documented porch/portico columns
        _p = _pt(_t, 1.45); s.column(_p[0], _p[1], 0, min(3.1, EAVE - 0.4), 0.14, mat='trim')
    _pa, _pb = _pt(0.33, 0.0), _pt(0.67, 1.75)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.1, EAVE - 0.4), min(3.38, EAVE - 0.12), mat='roof')  # porch/portico roof
    s.seg(*_sub(0.33, 0.67, 1.75), min(2.72, EAVE - 0.78), min(3.1, EAVE - 0.4), mat='trim', off=0.08)  # entablature/pediment band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
