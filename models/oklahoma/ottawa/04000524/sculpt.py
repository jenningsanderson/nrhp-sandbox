#!/usr/bin/env python3
"""Riviera Courts--Motel (04000524), 1 mi. W of Main on US 69A, Miami, Oklahoma.
Evidence: Section 7 + Photos 1-2 viewed: 1937 Mission Revival motor court, fifteen units in wide V under continuous roofline, single-story oversize painted brick, roof slopes from front parapet to rear, each unit entrance beside tall window recessed in brick with concrete stoop, garages between units, recessed brick course near top; center single-story rectangular gable-roofed operator house/office same brick, shed canopy over west entrance, low brick walls at steps.
MATCH: ASSUMPTIVE identity_held complex: V-court footprint score 32.0 dist 8.0m area 1442.5m2 chosen over nearer center-house footprint (33.3/6.7m/211.9m2); both footprints embedded, house modelled in courtyard. 2 contributing buildings. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled rect u[-15.4,41.2] v[-48.4,31.7] (footprint u[-15.4,41.2] v[-48.4,31.7]), eave 3.4m total 5.4m.
Held: identity_held complex V-court+house, two GERS; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="04000524"; NAME='Riviera Courts--Motel'; GERS="6bf9aaf0-5545-4fec-a792-2d311034e540"
ANG=0; EAVE=3.4; TOTAL=5.4
WALL=[0.8, 0.76, 0.7, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-94.900551,36.865819)
FOOTPRINTS=[{'gersId': '6bf9aaf0-5545-4fec-a792-2d311034e540', 'version': 1, 'outline': [[-94.9000875, 36.8658985], [-94.9001358, 36.8660058], [-94.900573, 36.8658491], [-94.9006052, 36.8659049], [-94.9005194, 36.8659092], [-94.900522, 36.8661066], [-94.900691, 36.8661066], [-94.9006991, 36.8658727], [-94.9006535, 36.8657783], [-94.9007098, 36.8657526], [-94.9007232, 36.8653813], [-94.9006159, 36.8653813], [-94.9006213, 36.8657054], [-94.9000875, 36.8658985]]}, {'gersId': '263eb39b-927d-4e2f-b76e-eda9ce0ccce7', 'version': 1, 'outline': [[-94.900278, 36.8656388], [-94.9004013, 36.8657418], [-94.9005113, 36.8656624], [-94.9003799, 36.8655551], [-94.900278, 36.8656388]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000075029a089bb957c0e69315c3d56e42405dbd2fd39bb957c0bb922e47d96e424047aaeffca2b957c0b1e2af24d46e4240e226fe83a3b957c01b79c5f8d56e4240771a1f1ca2b957c01ba7d71cd66e424006d50627a2b957c0c5ecc094dc6e42404c33ddeba4b957c0c5ecc094dc6e42405882d60da5b957c0e67fa8ead46e4240cae1934ea4b957c0120bc6d2d16e4240f38bb73aa5b957c0a7b62ffbd06e4240e7afeb72a5b957c0f5087fd0c46e42407d30dfb0a3b957c0f5087fd0c46e42402f6585c7a3b957c03d7c3e6fcf6e424075029a089bb957c0e69315c3d56e4240",-94.900551,36.865819)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-15.4,41.2,-48.4,31.7
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.prism([(-15.4,-48.4),(-5.8,-48.4),(-6.3,-12.6),(-9.2,-4.5),(-13.2,5.9),(-12.5,31.7),(2.5,31.7),(2.8,9.9),(-4.9,9.5),(-2.0,3.3),(36.9,20.6),(41.2,8.7),(-2.0,-2.0),(-6.0,-6.0)],0,EAVE,mat='wall',cap='roof')  # V court outline prism
    s.walls(6,22,-26,-11,0,3.3); s.roof_gable(6,22,-26,-11,3.3,TOTAL,axis='u',over=0.4)  # center house (approx rect in diamond footprint)
    # Stage 2: openings/features
    for i in range(7):
        v=-44+i*6.2; s.win(((-5.9,v),(-5.9,v+5)),0.35,1.0,0.15,2.5,'door'); s.win(((-5.9,v),(-5.9,v+5)),0.72,1.1,0.8,2.7)
    for i in range(8):
        t=0.08+i*0.12; seg=((-2.0,1.0),(39.0,7.5)); s.win(seg,t,1.0,0.15,2.5,'door'); s.win(seg,min(t+0.045,0.98),1.1,0.8,2.7)
    s.win(((6,-26),(6,-11)),0.5,1.1,0.15,2.6,'door'); s.win(((6,-26),(6,-11)),0.22,1.2,0.9,2.6); s.win(((6,-26),(6,-11)),0.78,1.2,0.9,2.6)
    for t in (0.3,0.7): s.win(((22,-11),(22,-26)),t,1.2,0.9,2.6); s.win(((6,-11),(22,-11)),t,1.2,0.9,2.6)
    # Stage 3: materials/refinement
    s.seg((-5.8,-48.4),(-6.3,-12.6),3.05,3.4,mat='trim',off=0.1); s.seg((-2.0,1.0),(39.0,7.5),3.05,3.4,mat='trim',off=0.1)  # recessed course/parapet line
    s.box(3.8,6.2,-20.5,-16.5,2.7,3.0,mat='roof')  # house entrance shed canopy
    s.chimney(18,-18.5,4.4,6.2,0.7)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
