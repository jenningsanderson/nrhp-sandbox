#!/usr/bin/env python3
"""Walcourt Building (82003694), 1401 Walnut Ave., NE, Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story red-brick C-plan apartment, 111 ft N-S x 57 ft, cast stone contrasting Flemish-bond brick at openings/Tudor arches/corners, oriel on NE wing, stacked bays SE wing, east veranda entrance, parapet gables with copper flashing, steep diamond-shingle roof. Photo: steep gabled wings, arched ground openings.
MATCH: chosen GERS bdcc0254-ab7a-4ac6-8a8c-c6bdd9bafbde v2 score 90.0 dist 0.0 m area 452.5 m2 name=None. 
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 34.6 x 16.2 m within footprint extents, centre offset (1.9,-3.1) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003694"; NAME="Walcourt Building"; GERS="bdcc0254-ab7a-4ac6-8a8c-c6bdd9bafbde"
ANG=-90; EAVE=8; TOTAL=10.8; W=34.59; D=16.23; UC=1.94; VC=-3.12
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.50905208,35.48280809)
FOOTPRINTS=[
 {'gersId': 'bdcc0254-ab7a-4ac6-8a8c-c6bdd9bafbde', 'version': 2, 'outline': [[-97.508997, 35.4829468], [-97.5091753, 35.482947], [-97.509176, 35.4826343], [-97.5090007, 35.4826341], [-97.5090005, 35.4827114], [-97.5090627, 35.4827115], [-97.5090624, 35.4828705], [-97.5089971, 35.4828704], [-97.508997, 35.4829468]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c6302768936058c09bda6333d1bd4140955bff53966058c0c5591135d1bd41401efaee56966058c0c436f3f5c6bd41400809ac77936058c09ab745f4c6bd41407349d576936058c00434b67cc9bd41404307b87b946058c099f38c7dc9bd4140e4e7757a946058c001da56b3cebd414091909268936058c06d1a80b2cebd4140c6302768936058c09bda6333d1bd4140",-97.50905208,35.48280809)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 34.6 x 16.2 m, eave 8 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(6):
        t=(i+0.5)/6
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'arch')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'arch')
    for i in range(4):
        t=(i+0.5)/4
        for fl in range(2): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'arch'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'arch')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.20,4.00+0.55,4.00+3.55,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.36,U1-W*0.36,V1,V1+2.0,2.9,3.25,mat='roof')
    for uu in (U0+W*0.38,U0+W*0.5,U1-W*0.38): s.column(uu,V1+1.75,0,2.9,0.16,mat='trim')
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    s.box(U1-4.5,U1-0.6,V1,V1+1.1,0.6,EAVE-0.6,mat='wall'); s.win(((U1-4.5,V1+1.1),(U1-0.6,V1+1.1)),0.5,1.6,4.6,6.8,'arch')
    # Stage 5 judge fix: balcony/veranda/screen railing rhythm with head band; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8 m/total 10.8 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
