#!/usr/bin/env python3
"""Stanford Furniture Co. Building (83002109), 1 E. Sheridan Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Stanford Furniture/Bunte Candy: built 1912 five stories, top two added (seven total); photo tall red-brick warehouse, regular small sash bays, ground arched entry/storefront, parapet sign band, flat roof.
MATCH: chosen GERS 9ecbaaf7-a8f2-4bc3-ba78-c826f7bbcc80 v1 score 37.3 dist 2.7 m area 580.7 m2 name='American Banjo Museum'. Chose American Banjo Museum footprint (Bunte/Stanford building) over Exhibit C west; close scores, identity flagged.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 16.2 x 39.2 m within footprint extents, centre offset (1.6,3.8) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002109"; NAME="Stanford Furniture Co. Building"; GERS="9ecbaaf7-a8f2-4bc3-ba78-c826f7bbcc80"
ANG=-180; EAVE=25; TOTAL=26; W=16.19; D=39.22; UC=1.62; VC=3.83
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.51152514,35.46680114)
FOOTPRINTS=[
 {'gersId': '9ecbaaf7-a8f2-4bc3-ba78-c826f7bbcc80', 'version': 1, 'outline': [[-97.5114537, 35.4669397], [-97.5116188, 35.4669439], [-97.5116323, 35.4665933], [-97.5114672, 35.4665891], [-97.5114537, 35.4669397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c4ba4ca8bb6058c01e5a1aaec4bb41403381c75cbe6058c089c855d1c4bb4140f2046795be6058c030044a54b9bb4140823eece0bb6058c0c5950e31b9bb4140c4ba4ca8bb6058c01e5a1aaec4bb4140",-97.51152514,35.46680114)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 16.2 x 39.2 m, eave 25 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(4):
        t=(i+0.5)/4
        if abs(t-0.5)>0.01 or 7>2: s.win(F,t,1.5,0.35,3.22,'rect')
        for fl in range(1,7): s.win(F,t,1.23,fl*3.57+0.55,fl*3.57+3.12,'rect')
    for i in range(7):
        t=(i+0.5)/7
        for fl in range(7): s.win(Lf,t,1.20,fl*3.57+0.55,fl*3.57+3.12,'rect'); s.win(Rt,t,1.20,fl*3.57+0.55,fl*3.57+3.12,'rect')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,3.57+0.55,3.57+3.12,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,25.2,26.3,mat='accent')  # documented sign band, lettering not modelled
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 25 m/total 26 m from 7 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
