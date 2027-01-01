#!/usr/bin/env python3
"""Cotton-Exchange Building (80003282), 218 N. Harvey St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Ten-story red-brick/limestone, 65x75 ft base; ornate north/west, ground square openings between limestone columns, middle eight floors bays of three windows with limestone spandrels/corner sheathing, top ornamental limestone with simulated torches; plain south/east.
MATCH: chosen GERS 2d4ce724-3c09-46dd-8773-6b6ecbfc83f0 v1 score 90.0 dist 0.0 m area 953.2 m2 name='Court Plaza'. Footprint larger than 65x75 ft nomination base; modelled on footprint, flagged merged/oversize.
Frame: u at 90 deg, front facade at +v (180 deg math), modelled 31.7 x 31.5 m within footprint extents, centre offset (4.5,2.6) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003282"; NAME="Cotton-Exchange Building"; GERS="2d4ce724-3c09-46dd-8773-6b6ecbfc83f0"
ANG=90; EAVE=34; TOTAL=35.2; W=31.74; D=31.49; UC=4.54; VC=2.61
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-97.51765737,35.46957598)
FOOTPRINTS=[
 {'gersId': '2d4ce724-3c09-46dd-8773-6b6ecbfc83f0', 'version': 1, 'outline': [[-97.5175125, 35.4697528], [-97.5178529, 35.4697606], [-97.5178591, 35.4695173], [-97.5178598, 35.4694815], [-97.5178138, 35.4694805], [-97.5177237, 35.4694784], [-97.5176939, 35.4694777], [-97.5176515, 35.4694766], [-97.5175184, 35.4694735], [-97.5175179, 35.4695057], [-97.5175165, 35.4696098], [-97.5175133, 35.4697206], [-97.5175125, 35.4697528]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005bb1bfec1e6158c02b9a18dc20bc4140e1687d80246158c084f9861d21bc4140e79b7e9a246158c0ff33942419bc4140703a6e9d246158c0dc4944f817bc4140b81a7edc236158c00ccee0ef17bc41404ef79562226158c0d61643de17bc4140ad7598e5216158c0c4d963d817bc41406ccec133216158c05f9e29cf17bc414002c57e051f6158c0596b28b517bc41400ee665031f6158c08e6445c318bc4140fca886fd1e6158c0c870862c1cbc4140afaf1af01e6158c0f6a0fbcd1fbc41405bb1bfec1e6158c02b9a18dc20bc4140",-97.51765737,35.46957598)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 31.7 x 31.5 m, eave 34 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(7):
        t=(i+0.5)/7
        if abs(t-0.5)>0.01 or 10>2: s.win(F,t,1.5,0.35,3.05,'rect')
        for fl in range(1,10): s.win(F,t,1.23,fl*3.40+0.55,fl*3.40+2.95,'rect')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(10): s.win(Lf,t,1.20,fl*3.40+0.55,fl*3.40+2.95,'rect'); s.win(Rt,t,1.20,fl*3.40+0.55,fl*3.40+2.95,'rect')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.20,3.40+0.55,3.40+2.95,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,6.1-0.4,6.1,mat='trim',off=0.12)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 34 m/total 35.2 m from 10 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
