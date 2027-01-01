#!/usr/bin/env python3
"""Narcissa D-X Gas Station (03001240), 15050 S OK 69, Miami, Oklahoma.
Evidence: Section 7 + Photos viewed: brick store/gas station, long rectangular T-plan, hipped asphalt roof N-S ridge bisected by cross-hip; west porte-cochere over pump area toward Route 66; west front center store windows/entrance flanked by solid brick ends, multi-light fixed windows (7x3 and 3x3), five-panel doors at ends, projecting brick chimney north slope, east projecting wing with gable; attached Quonset hut south (noncontributing, not modelled).
MATCH: ASSUMPTIVE identity_held: nearest footprint 13.1m, score 26.9, area 85.5m2, margin 13.8; address 15050 S OK 69 road alignment; 10.9x8.1m brick block fits station (Quonset excluded). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -88.7deg, modelled rect u[-5.4,5.4] v[-4.1,4.0] (footprint u[-5.4,5.4] v[-4.1,4.0]), eave 3.7m total 5.6m.
Held: identity_held assumptive nearest<=25m; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="03001240"; NAME='Narcissa D-X Gas Station'; GERS="cd732518-f62e-4352-9619-228bf4e95440"
ANG=-88.7; EAVE=3.7; TOTAL=5.6
WALL=[0.42, 0.24, 0.19, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-94.926832,36.800665)
FOOTPRINTS=[{'gersId': 'cd732518-f62e-4352-9619-228bf4e95440', 'version': 1, 'outline': [[-94.9267862, 36.8006166], [-94.9267889, 36.8007132], [-94.9268774, 36.8007132], [-94.9268774, 36.8006166], [-94.9267862, 36.8006166]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000095d8107750bb57c03ed1d09a7a664240eff2638250bb57c0ddbc27c57d664240b21996f551bb57c0ddbc27c57d664240b21996f551bb57c03ed1d09a7a66424095d8107750bb57c03ed1d09a7a664240",-94.926832,36.800665)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-5.4,5.4,-4.1,4.0
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=3.4,over=0.45)
    # Stage 2: openings/features
    s.win(B,0.5,1.2,0.2,2.7,'door')  # west front (B=-v=west)
    for t in (0.28,0.72): s.win(B,t,2.2,0.9,2.8)  # multi-light store windows
    s.win(B,0.08,1.0,0.2,2.5,'door'); s.win(B,0.92,1.0,0.2,2.5,'door')
    for t in (0.3,0.5,0.7): s.win(F,t,1.1,1.0,2.7)
    s.win(L,0.5,1.0,0.2,2.5,'door'); s.win(L,0.25,0.8,1.2,2.5); s.win(L,0.75,0.8,1.2,2.5)
    # Stage 3: materials/refinement
    s.box(-1.8,1.8,V0-3.6,V0,3.15,3.55,mat='roof')  # porte-cochere slab/hip mass
    s.roof_hip(-1.9,1.9,V0-3.7,V0+0.4,3.55,4.7,inset=1.5,over=0.25)
    for u in (-1.6,1.6): s.column(u,V0-3.3,0,3.2,0.22,mat='wall')
    s.chimney(U0+1.2,0,4.2,6.2,0.75); s.band(U0,U1,V0,V1,3.35,3.7,mat='trim',off=0.07)
    # Stage 5 judge fix: entry steps at central door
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
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
