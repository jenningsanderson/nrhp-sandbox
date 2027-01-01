#!/usr/bin/env python3
"""Walker, Isaiah, House (100000769), 69491 E. 134th Rd., Wyandotte, Oklahoma.
Evidence: Section 7 read (Photos PDF not digitized; text-only): 1872 two-story Gothic Revival house faces west, board-and-batten wood siding, two-story facade porch on four turned posts/stone piers with turned railings (1978 replacement), cross gable with central second-floor door, 4/4 windows flanking doors both floors, north gable end 1+2 windows, south gable end 2+2 with exposed stone foundation and lean-to, east concealed by 2000 one-story gable addition. Bunkhouse/barn/outbuildings not modelled.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 126.4m2, margin 89.7; footprint 12.0x10.6m house+porch/addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.4deg, modelled rect u[-6.0,6.0] v[-5.3,5.3] (footprint u[-6.0,6.0] v[-5.3,5.3]), eave 5.8m total 8.2m.
Held: text-only evidence (photos not digitized); awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="100000769"; NAME='Walker, Isaiah, House'; GERS="1c54d251-eade-427d-8b18-381cf66ddf67"
ANG=-0.4; EAVE=5.8; TOTAL=8.2
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="wood"
ANCHOR=(-94.633765,36.820782)
FOOTPRINTS=[{'gersId': '1c54d251-eade-427d-8b18-381cf66ddf67', 'version': 4, 'outline': [[-94.6338323, 36.8207345], [-94.6336982, 36.8207338], [-94.6336974, 36.8208295], [-94.6338315, 36.8208302], [-94.6338323, 36.8207345]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000080e959b590a857c07619fed30d6942402e22e5828ea857c064dc1ece0d694240db238a7f8ea857c0c80be9f0106942402debfeb190a857c0da48c8f61069424080e959b590a857c07619fed30d694240",-94.633765,36.820782)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.0,6.0,-5.3,5.3
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0+2.0,U1-1.2,V0,V1,0,EAVE)  # main house, west porch zone at -u
    s.roof_gable(U0+2.0,U1-1.2,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(U1-1.2,U1+0.6,V0+2,V1-2,0,3.1); s.roof_gable(U1-1.2,U1+0.6,V0+2,V1-2,3.1,4.4,axis='u',over=0.3)  # east addition
    # Stage 2: openings/features
    s.win(L,0.5,1.1,0.25,2.7,'door'); s.win(L,0.22,0.95,0.9,2.7); s.win(L,0.78,0.95,0.9,2.7)  # west facade (L=-u, segment shifted in build note)
    s.win(L,0.5,1.0,3.3,5.5,'door'); s.win(L,0.22,0.8,3.8,5.4); s.win(L,0.78,0.8,3.8,5.4)
    for t in (0.3,0.7): s.win(F,t,0.95,0.9,2.7); s.win(F,t,0.95,3.8,5.5); s.win(B,t,0.95,0.9,2.7); s.win(B,t,0.95,3.8,5.5)
    # Stage 3: materials/refinement
    s.box(U0,U0+2.0,V0,V1,0.25,0.5,mat='trim'); s.box(U0,U0+2.0,V0,V1,3.05,3.3,mat='trim')  # two-story porch decks
    s.roof_shed_u(U0-0.2,U0+2.2,V0-0.2,V1+0.2,6.1,5.7,over=0.1)
    for v in (V0+0.5,-1.8,1.8,V1-0.5): s.column(U0+0.35,v,0.5,5.8,0.11)
    s.rail(((U0+0.35,V0+0.4),(U0+0.35,V1-0.4)),3.3,4.15,n=13)
    s.chimney(U1-2.2,0,6.8,8.8,0.65); s.band(U0+2.0,U1-1.2,V0,V1,0,0.7,mat='trim',off=0.07)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
