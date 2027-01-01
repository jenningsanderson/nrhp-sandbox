#!/usr/bin/env python3
"""Elks Lodge Building (80003284), 401 N. Harvey St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Five-story limestone Italian Renaissance (projected twelve), 105x144 ft; ground cut-limestone openings with flattened arches, second-floor double-arched windows with red-tile arch fill, medallions and wrought-iron balconies, third rectangular windows, massive architrave/cornice above third, two plainer top floors.
MATCH: chosen GERS caef5523-8efd-4df7-8d7e-fdc375d9ca98 v3 score 90.0 dist 0.0 m area 511.6 m2 name=None. Footprint much smaller than 105x144 ft nomination; modelled on footprint, flagged too-small.
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 22.0 x 27.6 m within footprint extents, centre offset (3.0,-1.6) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003284"; NAME="Elks Lodge Building"; GERS="caef5523-8efd-4df7-8d7e-fdc375d9ca98"
ANG=-90; EAVE=19; TOTAL=20; W=22.00; D=27.56; UC=3.00; VC=-1.59
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.38, 0.16, 0.13, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51967140,35.47118770)
FOOTPRINTS=[
 {'gersId': 'caef5523-8efd-4df7-8d7e-fdc375d9ca98', 'version': 3, 'outline': [[-97.5196481, 35.4712209], [-97.5198353, 35.4712253], [-97.5198409, 35.4710681], [-97.5195438, 35.4710611], [-97.5195369, 35.4712575], [-97.5196467, 35.4712601], [-97.5196481, 35.4712209]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006dbb1aea416158c0895869f750bc41409b3347fb446158c01e46521c51bc4140e327c412456158c02cd8a1f54bbc4140bb75a334406158c07a75e9ba4bbc41402da4b217406158c0533f6f2a52bc41405b7e3be4416158c071b43e4052bc41406dbb1aea416158c0895869f750bc4140",-97.51967140,35.47118770)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 22.0 x 27.6 m, eave 19 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(5):
        t=(i+0.5)/5
        if abs(t-0.5)>0.01 or 5>2: s.win(F,t,1.5,0.35,3.40,'arch')
        for fl in range(1,5): s.win(F,t,1.23,fl*3.80+0.55,fl*3.80+3.35,'arch')
    for i in range(4):
        t=(i+0.5)/4
        for fl in range(5): s.win(Lf,t,1.20,fl*3.80+0.55,fl*3.80+3.35,'arch'); s.win(Rt,t,1.20,fl*3.80+0.55,fl*3.80+3.35,'arch')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,3.80+0.55,3.80+3.35,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,EAVE*0.62,EAVE*0.68,mat='trim',off=0.22)
    for i in range(5): s.rail(((U0+W*(i+0.22)/5,V1+0.45),(U0+W*(i+0.78)/5,V1+0.45)),5.9,6.7,n=5)
    # Stage 5 judge fix: documented arched openings aligned on the front face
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19 m/total 20 m from 5 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
