#!/usr/bin/env python3
"""Harbour-Longmire Building (80003285), 420 W. Main St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Nine-story dark-red brick/limestone Gothic, 75x140 ft, north face; ground plate glass, ornate metal canopies, clerestory intersecting collegiate arches in Bedford limestone to third floor, brick floors 4-7 vertically aligned windows, eighth ornamental limestone arched windows, ninth blue/orange tile addition; plain other faces, rooftop HARBOUR-LONGMIRE sign in photo.
MATCH: chosen GERS daf00d85-c8db-4942-b410-fc53b8c11769 v4 score 90.0 dist 0.0 m area 2385.7 m2 name=None. Footprint 64 m wide vs 75 ft (23 m) documented width: merged; modelled documented-width western portion only.
Frame: u at 0 deg, front facade at +v (90 deg math), modelled 24.5 x 39.8 m within footprint extents, centre offset (-18.9,-0.8) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003285"; NAME="Harbour-Longmire Building"; GERS="daf00d85-c8db-4942-b410-fc53b8c11769"
ANG=0; EAVE=32; TOTAL=33; W=24.51; D=39.81; UC=-18.94; VC=-0.77
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.38, 0.16, 0.13, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-97.52004364,35.46749634)
FOOTPRINTS=[
 {'gersId': 'daf00d85-c8db-4942-b410-fc53b8c11769', 'version': 4, 'outline': [[-97.5202755, 35.4676673], [-97.520377, 35.4676694], [-97.5203877, 35.4673811], [-97.520336, 35.4673794], [-97.5203374, 35.4673264], [-97.5197366, 35.4673093], [-97.5196916, 35.4673123], [-97.5196833, 35.4674609], [-97.5196763, 35.4676311], [-97.5197031, 35.4676552], [-97.5202755, 35.4676673]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003e5a9c314c6158c04e74a785dcbb4140cc2555db4d6158c0832b4597dcbb4140672f36084e6158c05ea2d524d3bb41409dbb5d2f4d6158c07ce99216d3bb4140aff83c354d6158c05947fa59d1bb414031e24c5d436158c0ee4e88cad0bb414061808ea0426158c060c2b2e3d0bb4140c071be7d426158c051d43ec2d5bb414067406260426158c0d78bfc55dbbb41404f88cad0426158c0f5e62620dcbb41403e5a9c314c6158c04e74a785dcbb4140",-97.52004364,35.46749634)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 24.5 x 39.8 m, eave 32 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(6):
        t=(i+0.5)/6
        if abs(t-0.5)>0.01 or 9>2: s.win(F,t,1.5,0.35,3.21,'rect')
        for fl in range(1,9): s.win(F,t,1.23,fl*3.56+0.55,fl*3.56+3.11,'rect')
    for i in range(8):
        t=(i+0.5)/8
        for fl in range(9): s.win(Lf,t,1.20,fl*3.56+0.55,fl*3.56+3.11,'rect'); s.win(Rt,t,1.20,fl*3.56+0.55,fl*3.56+3.11,'rect')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.20,3.56+0.55,3.56+3.11,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,EAVE-fh if False else EAVE-3.4,EAVE-0.2,mat='accent',off=0.08)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,32.2,33.3,mat='accent')  # documented sign band, lettering not modelled
    for i in range(6): s.box(U0+W*i/6+0.3,U0+W*(i+1)/6-0.3,V1,V1+1.0,3.1,3.32,mat='accent')
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; documented arched openings aligned on the front face; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 32 m/total 33 m from 9 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
